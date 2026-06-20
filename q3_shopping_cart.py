

def add_item(item, cart=[]):
    cart.append(item)
    return cart


print("Part A - Bug Demonstration")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))

print("\n" + "=" * 50)


def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart


print("Part B - Fixed Version")
print(add_item_fixed("apple"))
print(add_item_fixed("banana"))

print("\n" + "=" * 50)



def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }

    cart["items"].append(item)


def update_price(price_tuple, new_price):
    

    price_tuple[0] = new_price


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = total * cart["discount"] / 100
    final_total = total - discount_amount

    return final_total

cart1 = create_cart("Aarav", 10)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 500, 2)

cart2 = create_cart("Diya", 5)

add_to_cart(cart2, "Book", 300, 3)
add_to_cart(cart2, "Pen", 20, 5)

print("Customer 1 Cart")
print(cart1)

print("\nCustomer 2 Cart")
print(cart2)

print("\nCustomer 1 Total =", calculate_total(cart1))
print("Customer 2 Total =", calculate_total(cart2))

print("\n" + "=" * 50)


price_data = (100, 200, 300)

try:
    update_price(price_data, 150)
except TypeError as e:
    print("Error:", e)

print("\n" + "=" * 50)
