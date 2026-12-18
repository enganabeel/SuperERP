API_URL = 'https://api.moyasar.com/v1/'

# Currencies accepted by this integration (Moyasar settles in SAR).
SUPPORTED_CURRENCIES = ['SAR']

# Payment method codes linked to the provider on install. Codes that do not exist in the
# database are ignored; extra methods can be added from the provider form.
DEFAULT_PAYMENT_METHOD_CODES = {'card', 'mada'}

# Moyasar invoice status -> handling in Odoo.
STATUS_MAPPING = {
    'pending': ('initiated', 'on_hold'),
    'done': ('paid',),
    'canceled': ('canceled', 'expired', 'voided', 'failed'),
}
