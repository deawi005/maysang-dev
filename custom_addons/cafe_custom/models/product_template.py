from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = "product.template"

    cafe_prep_time = fields.Integer(string="Phút pha chế", default=0)
    cafe_is_signature = fields.Boolean(string="Món đặc trưng")
    cafe_recipe_note = fields.Text(string="Ghi chú pha chế")

    @api.constrains("cafe_prep_time")
    def _check_cafe_prep_time(self):
        for product in self:
            if product.cafe_prep_time < 0:
                raise ValidationError(
                    _("Phút pha chế phải lớn hơn hoặc bằng 0.")
                )