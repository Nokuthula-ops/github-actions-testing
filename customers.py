
customers = {}


def add_customer(customer_id, name, email):
    if customer_id in customers:
        raise ValueError("Customer already exists")

    customers[customer_id] = {
        "name": name,
        "email": email
    }

    return customers[customer_id]


def get_customer(customer_id):
    return customers.get(customer_id)


def update_customer(customer_id, name, email):
    if customer_id not in customers:
        raise ValueError("Customer not found")

    customers[customer_id] = {
        "name": name,
        "email": email
    }

    return customers[customer_id]


def delete_customer(customer_id):
    if customer_id not in customers:
        raise ValueError("Customer not found")

    del customers[customer_id]
    return True

