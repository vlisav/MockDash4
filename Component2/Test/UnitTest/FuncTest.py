import unittest

class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

class TestInventory(unittest.TestCase):
    def test_add_item(self):
        inv = Inventory()
        inv.add_item("apple")
        self.assertIn("apple", inv.items)

if __name__ == '__main__':
    unittest.main()
