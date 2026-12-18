import logging
from urllib.parse import parse_qsl, quote, urlsplit, urlunsplit

from odoo import _, models
from odoo.exceptions import ValidationError

from odoo.addons.payment import utils as payment_utils
from odoo.addons.payment_moyasar import const

_logger = logging.getLogger(__name__)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    # === BUSINESS METHODS - PAYMENT FLOW === #

    def _get_specific_rendering_values(self, processing_values):
        """ Create a Moyasar invoice and return the values to redirect the customer to it. """
        res = super()._get_specific_rendering_values(processing_values)
        if self.provider_code != 'moyasar':
            return res

        invoice = self.provider_id._moyasar_make_request(
            'invoices', payload=self._moyasar_prepare_invoice_payload()
        )
        self.provider_reference = invoice['id']

        # A GET form drops the query string of its action, so move it into hidden inputs.
        parts = urlsplit(invoice['url'])
        return {
            'api_url': urlunsplit((parts.scheme, parts.netloc, parts.path, '', '')),
            'url_params': dict(parse_qsl(parts.query)),
        }

    def _moyasar_prepare_invoice_payload(self):
        """ Build the payload of the Moyasar invoice creation request. """
        base_url = self.provider_id.get_base_url().rstrip('/')
        reference = quote(self.reference, safe='')
        return {
            'amount': payment_utils.to_minor_currency_units(self.amount, self.currency_id),
            'currency': self.currency_id.name,
            'description': self.reference,
            'success_url': f'{base_url}/payment/moyasar/return/{reference}',
            'back_url': f'{base_url}/payment/moyasar/back/{reference}',
            'callback_url': f'{base_url}/payment/moyasar/webhook',
            'metadata': {'odoo_reference': self.reference},
        }

    # === BUSINESS METHODS - NOTIFICATION PROCESSING === #

    def _get_tx_from_notification_data(self, provider_code, notification_data):
        """ Find the transaction from its reference or from the Moyasar invoice id. """
        tx = super()._get_tx_from_notification_data(provider_code, notification_data)
        if provider_code != 'moyasar' or len(tx) == 1:
            return tx

        domain = [('provider_code', '=', 'moyasar')]
        if notification_data.get('ref'):
            domain.append(('reference', '=', notification_data['ref']))
        elif notification_data.get('invoice_id'):
            domain.append(('provider_reference', '=', notification_data['invoice_id']))
        else:
            raise ValidationError("Moyasar: " + _("Received data with missing reference."))
        tx = self.search(domain, limit=1)
        if not tx:
            raise ValidationError("Moyasar: " + _(
                "No transaction found matching %s.", notification_data.get('ref')
                or notification_data.get('invoice_id')
            ))
        return tx

    def _process_notification_data(self, notification_data):
        """ Verify the invoice status directly with Moyasar and update the transaction.

        The data received from the redirection or the webhook is never trusted: the status and
        the amount are always read back from the Moyasar API.
        """
        super()._process_notification_data(notification_data)
        if self.provider_code != 'moyasar':
            return
        if not self.provider_reference:
            raise ValidationError("Moyasar: " + _("The transaction has no Moyasar invoice."))

        invoice = self.provider_id._moyasar_make_request(
            f'invoices/{self.provider_reference}', method='GET'
        )
        status = invoice.get('status')
        _logger.info("Moyasar invoice %s has status %s", self.provider_reference, status)

        if status in const.STATUS_MAPPING['done']:
            expected = payment_utils.to_minor_currency_units(self.amount, self.currency_id)
            if invoice.get('amount') != expected or invoice.get('currency') != self.currency_id.name:
                self._set_error(_(
                    "Moyasar: the paid amount (%(paid)s %(cur)s) does not match the expected "
                    "amount.", paid=invoice.get('amount'), cur=invoice.get('currency')
                ))
                return
            self._set_done(extra_allowed_states=('canceled',))
        elif status in const.STATUS_MAPPING['pending']:
            if notification_data.get('cancelled'):
                self._set_canceled(_("The customer left the Moyasar payment page."))
            else:
                self._set_pending()
        elif status in const.STATUS_MAPPING['canceled']:
            self._set_canceled(_("The Moyasar invoice is %s.", status))
        else:
            _logger.warning("Unhandled Moyasar invoice status: %s", status)
            self._set_error(_("Received data with unknown status: %s", status))
