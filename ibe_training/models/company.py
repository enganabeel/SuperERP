from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    ibe_training_payment_info = fields.Text(
        string="بيانات السداد للدورات",
        help="تظهر للمتدرب بعد الحجز (حساب بنكي، آيبان، طريقة إرسال الإيصال...). تُدخل المدفوعات يدويًا من شاشة التسجيل.")
    ibe_training_min_attendance = fields.Float(string="الحد الأدنى للحضور للشهادة (%)", default=75.0)
