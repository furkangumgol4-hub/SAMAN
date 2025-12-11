def product_details(product_id, name, quantity, price):
    result = (
        f"Product ID: {product_id}\n"
        f"Product Name: {name}\n"
        f"Quantity: {quantity}\n"
        f"Price: {price}"
    )
    return result


if __name__ == "_main_":
    product_id = "P101"
    name = "pipe"
    quantity = 5
    price = 450

    print(product_details(product_id, name, quantity, price))