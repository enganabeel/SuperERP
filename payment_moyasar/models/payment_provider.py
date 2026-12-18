import logging

import requests

from odoo import _, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.payment_moyasar import const

_logger = logging.getLogger(__name__)


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(
        selection_add=[('moyasar', "Moyasar")], ondelete={'moyasar': 'set default'}
    )
    moyasar_secret_key = fields.Char(
        string="Secret API Key",
        help="The secret key (sk_test_... or sk_live_...) from the Moyasar dashboard.",
        required_if_provider='moyasar',
        groups='base.group_system',
    )
    moyasar_publishable_key = fields.Char(
        string="Publishable API Key",
        help="The publishable key (pk_test_... or pk_live_...). Kept for reference.",
        groups='base.group_system',
    )
    moyasar_webhook_secret = fields.Char(
        string="Webhook Secret Token",
        help="The secret token configured for the webhook in the Moyasar dashboard. When set, "
             "webhook calls that do not carry this token are ignored.",
        groups='base.group_system',
    )

    # === BUSINESS METHODS === #

    def _get_supported_currencies(self):
        supported_currencies = super()._get_supported_currencies()
        if self.code == 'moyasar':
            supported_currencies = supported_currencies.filtered(
                lambda c: c.name in const.SUPPORTED_CURRENCIES
            )
        return supported_currencies

    def _get_default_payment_method_codes(self):
        default_codes = super()._get_default_payment_method_codes()
        if self.code != 'moyasar':
            return default_codes
        return const.DEFAULT_PAYMENT_METHOD_CODES

    def _moyasar_make_request(self, endpoint, payload=None, method='POST'):
        """ Make a request to the Moyasar API and return the decoded JSON response.

        :param str endpoint: The endpoint, e.g. 'invoices' or 'invoices/<id>'.
        :param dict payload: The JSON body of the request.
        :param str method: The HTTP method.
        :return: The JSON response.
        :rtype: dict
        :raise ValidationError: If the communication with the API fails.
        """
        self.ensure_one()
        url = const.API_URL + endpoint
        try:
            response = requests.request(
                method, url, json=payload, auth=(self.moyasar_secret_key or '', ''), timeout=60
            )
            try:
                response.raise_for_status()
            except requests.exceptions.HTTPError:
                _logger.exception("Invalid API request at %s with data %s", url, payload)
                try:
                    detail = response.json().get('message') or response.text
                except ValueError:
                    detail = response.text
                raise ValidationError("Moyasar: " + _(
                    "The communication with the API failed. Moyasar gave us the following "
                    "information: '%s'", detail
                ))
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            _logger.exception("Unable to reach endpoint at %s", url)
            raise ValidationError(
                "Moyasar: " + _("Could not establish the connection to the API.")
            )
        return response.json()
