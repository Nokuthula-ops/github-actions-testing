
import unittest
from customer import (
    add_customer,
    get_customer,
    update_customer,
    delete_customer,
    customers
)


class TestCustomerFunctions(unittest.TestCase):

    def setUp(self):
        customers.clear()

    def test_add_customer(self):
        add_customer(1, "Thandi", "thandi@gmail.com")
        self.assertEqual(customers[1]["name"], "Thandi")

    def test_get_customer(self):
        add_customer(2, "Sipho", "sipho@gmail.com")
        result = get_customer(2)
        self.assertEqual(result["name"], "Sipho")

    def test_update_customer(self):
        add_customer(3, "John", "john@gmail.com")
        update_customer(3, "John Smith", "johnsmith@gmail.com")
        self.assertEqual(get_customer(3)["name"], "John Smith")

    def test_delete_customer(self):
        add_customer(4, "Mary", "mary@gmail.com")
        delete_customer(4)
        self.assertIsNone(get_customer(4))

    def test_duplicate_customer(self):
        add_customer(5, "Peter", "peter@gmail.com")

        with self.assertRaises(ValueError):
            add_customer(5, "Another Peter", "another@gmail.com")


if __name__ == "__main__":
    unittest.main()
