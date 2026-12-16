import unittest
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from coffee_shop_6 import CoffeeShop, validate_price

class CoffeeShopTests(unittest.TestCase):
    def setUp(self):
        self.shop = CoffeeShop()
    def test_total(self):
        self.assertEqual(self.shop.place_order([(1,2),(2,1)]).total, Decimal('9.25'))
    def test_invalid_orders(self):
        for selections in ([], [(9,1)], [(1,0)], [(1,-1)]):
            with self.assertRaises(ValueError): self.shop.place_order(selections)
        self.assertFalse(self.shop.orders)
    def test_unavailable(self):
        self.shop.toggle_availability(1)
        with self.assertRaises(ValueError): self.shop.place_order([(1,1)])
    def test_status(self):
        o = self.shop.place_order([(1,1)])
        self.assertEqual(self.shop.advance_order(o.order_id).status,'Preparing')
        self.assertEqual(self.shop.advance_order(o.order_id).status,'Ready')
        with self.assertRaises(ValueError): self.shop.advance_order(o.order_id)
    def test_missing_order(self):
        with self.assertRaises(ValueError): self.shop.get_order(9999)
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.shop.add_item(' coffee ',Decimal('3'))
    def test_prices(self):
        for price in ('0','-1','1.001','NaN','10000'):
            with self.assertRaises(ValueError): validate_price(Decimal(price))
    def test_price_snapshot(self):
        o = self.shop.place_order([(1,1)])
        self.shop.update_price(1,Decimal('3'))
        self.assertEqual(o.total,Decimal('2.50'))
    def test_persistence(self):
        with TemporaryDirectory() as d:
            path = Path(d)/'data.json'
            a = CoffeeShop(path)
            a.add_item('Tea',Decimal('2'))
            a.update_price(1,Decimal('3'))
            a.toggle_availability(2)
            o = a.place_order([(1,2)])
            a.advance_order(o.order_id)
            b = CoffeeShop(path)
            self.assertEqual(b.menu[5].name,'Tea')
            self.assertFalse(b.menu[2].available)
            self.assertEqual(b.menu[1].price,Decimal('3'))
            self.assertEqual(b.get_order(1001).status,'Preparing')
            self.assertEqual(b.get_order(1001).total,Decimal('6'))
            self.assertEqual(b.place_order([(1,1)]).order_id,1002)
if __name__ == '__main__': unittest.main()
