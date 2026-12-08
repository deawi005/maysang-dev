from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase


class TestCafeProductTemplate(TransactionCase):
    def test_valid_values_can_be_written_and_read(self):
        product = self.env["product.template"].create({
            "name": "Latte đá - unit test",
        })
        note = "Espresso, sữa tươi, đá; phục vụ lạnh."
        product.write({
            "cafe_prep_time": 5,
            "cafe_is_signature": True,
            "cafe_recipe_note": note,
        })
        product.flush_recordset()
        product.invalidate_recordset()

        self.assertEqual(product.cafe_prep_time, 5)
        self.assertTrue(product.cafe_is_signature)
        self.assertEqual(product.cafe_recipe_note, note)

    def test_negative_prep_time_is_rejected_on_write(self):
        product = self.env["product.template"].create({
            "name": "Latte đá - validation test",
            "cafe_prep_time": 5,
        })

        with self.assertRaises(ValidationError), self.env.cr.savepoint():
            product.write({"cafe_prep_time": -1})

        self.assertEqual(product.cafe_prep_time, 5)