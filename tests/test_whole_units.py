import unittest
from app.core import validate_datasets, DataValidationError


class Units(unittest.TestCase):
    def test_fractional_units(self):
        sale = dict(date="2026-01-01", product="Tea", sku="A", units_sold=1)
        stock = dict(product="Tea", sku="A", on_hand=5, safety_stock=0, lead_time_days=1)
        supplier = dict(supplier="Co", sku="A", unit_cost=1, capacity_units=10, min_order_qty=2,
                        quality_rate=95, on_time_rate=90, lead_time_days=1)
        validate_datasets([sale], [stock], [supplier])
        for key in ("min_order_qty", "capacity_units"):
            for value in ("2.5", True):
                with self.assertRaises(DataValidationError):
                    validate_datasets([sale], [stock], [{**supplier, key:value}])
