import unittest
from app.core import validate_procurement_plan, validate_datasets, DataValidationError


class CapacityTests(unittest.TestCase):
    def setUp(self):
        self.supplier = dict(sku="A", supplier="Local", capacity_units=10, min_order_qty=2,
                             lead_time_days=1, unit_cost=5, on_time_rate=90, quality_rate=95)
        self.sale = dict(sku="A", product="Tea", date="2026-10-10", units_sold=4)
        self.stock = dict(sku="A", product="Tea", on_hand=1, safety_stock=2, lead_time_days=1)

    def test_split_orders(self):
        line = dict(sku="A", supplier="Local", quantity=6)
        check = lambda q: validate_procurement_plan({"orders": [line, dict(line, quantity=q)]}, [self.supplier])
        self.assertEqual(check(4), [])
        self.assertIn("capacity", check(6)[0])
        self.assertTrue(check(-2))

    def test_repeated_keys(self):
        for stocks, suppliers in [(2, 1), (1, 2)]:
            with self.assertRaisesRegex(DataValidationError, "Duplicate"):
                validate_datasets([self.sale], [self.stock]*stocks, [self.supplier]*suppliers)

    def test_later_row(self):
        with self.assertRaisesRegex(DataValidationError, "row 2"):
            validate_datasets([self.sale, {}], [self.stock], [self.supplier])
