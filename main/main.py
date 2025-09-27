def calculate_total(cart):
    price_table = {"Apple": 0.75, "Beans": 2.00, "Cheese": 2.50, "Chicken": 4.00, \
        "Flour": 1.75, "Onion": 0.50, "Orange": 0.85, "Lettuce": 1.25, "Milk": 3.00,\
        "Tomato": 0.45
    }
    
    total_price = 0.0

    if not cart:
        return 0.0
    
    formatted_cart = []
    for item in cart:
        single_item = item.capitalize()
        formatted_cart.append(single_item)

    
    for cart_item in formatted_cart:
        if cart_item in price_table:
            total_price += price_table[cart_item]
    return total_price
        