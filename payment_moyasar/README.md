# Payment Provider: Moyasar (Odoo 18.0 Community)

Redirect flow: Odoo creates a Moyasar hosted invoice, sends the customer to it, then
verifies the invoice status server-side with the secret key (redirect and webhook data are
never trusted). Currency: SAR. Amount is checked against the order before marking it paid.

## Install (server admin)
1. Copy the `payment_moyasar` folder into an addons path of the Odoo server.
2. Restart Odoo, then Apps > Update Apps List, search "Moyasar", Install.
3. Accounting/Website > Payment Providers > Moyasar: paste the Secret API key
   (sk_test_... first), set State to Test mode, then Enabled for live (sk_live_...).
4. In the Moyasar dashboard add the webhook URL https://YOUR-DOMAIN/payment/moyasar/webhook
   and copy its secret token into "Webhook Secret Token" (optional but recommended).
5. Publish the provider on the website. HTTPS on a real domain is required by Moyasar for
   callbacks in live mode.

Routes: /payment/moyasar/return/<ref>, /payment/moyasar/back/<ref>, /payment/moyasar/webhook
Not implemented: tokenization, refunds from Odoo, manual capture.
