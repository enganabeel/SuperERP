import hmac
import json
import logging
import pprint

from odoo import http
from odoo.exceptions import ValidationError
from odoo.http import request

_logger = logging.getLogger(__name__)


class MoyasarController(http.Controller):

    @http.route(
        '/payment/moyasar/return/<string:reference>', type='http', auth='public',
        methods=['GET', 'POST'], csrf=False, save_session=False,
    )
    def moyasar_return(self, reference, **data):
        """ The customer paid (or tried to) and is redirected back by Moyasar. """
        _logger.info("Moyasar return for %s with data:\n%s", reference, pprint.pformat(data))
        request.env['payment.transaction'].sudo()._handle_notification_data(
            'moyasar', {'ref': reference}
        )
        return request.redirect('/payment/status')

    @http.route(
        '/payment/moyasar/back/<string:reference>', type='http', auth='public',
        methods=['GET', 'POST'], csrf=False, save_session=False,
    )
    def moyasar_back(self, reference, **data):
        """ The customer clicked the back button on the Moyasar page. """
        request.env['payment.transaction'].sudo()._handle_notification_data(
            'moyasar', {'ref': reference, 'cancelled': True}
        )
        return request.redirect('/payment/status')

    @http.route('/payment/moyasar/webhook', type='http', auth='public', methods=['POST'], csrf=False)
    def moyasar_webhook(self, **_kwargs):
        """ Server-to-server notification. Only used to trigger a verified status refresh. """
        try:
            payload = json.loads(request.httprequest.get_data(as_text=True) or '{}')
        except ValueError:
            payload = {}
        _logger.info("Moyasar webhook received:\n%s", pprint.pformat(payload))

        provider = request.env['payment.provider'].sudo().search(
            [('code', '=', 'moyasar'), ('state', '!=', 'disabled')], limit=1
        )
        secret = provider.moyasar_webhook_secret
        if secret and not hmac.compare_digest(
            str(payload.get('secret_token') or ''), secret
        ):
            _logger.warning("Moyasar webhook rejected: invalid secret token.")
            return request.make_response('', status=403)

        data = payload.get('data') if isinstance(payload.get('data'), dict) else {}
        candidates = [data.get('invoice_id'), payload.get('invoice_id'), data.get('id'),
                      payload.get('id')]
        for invoice_id in filter(None, candidates):
            try:
                request.env['payment.transaction'].sudo()._handle_notification_data(
                    'moyasar', {'invoice_id': invoice_id}
                )
                break
            except ValidationError:
                continue
        # Always acknowledge so that Moyasar does not keep retrying.
        return request.make_response('', status=200)
