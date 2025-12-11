from saman import product_details

def test_product_details():
    expected_output = (
        "Product ID: P101\n"
        "Product Name: pip\n"
        "Quantity: 5\n"
        "Price: 450"
    )

    assert product_details("P101", "pip", 5, 450) == expected_output