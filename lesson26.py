def greet( ):
    print("Hello Customer😊😊😊")
    print("No.1 Art Supplies Store😊😊😊")


greet( )

price_per_item=float(input("Enter the price per art in POUNDS(£):"))
items_bought=int(input("Enter the number of items bought:"))

def calculate_total( price , items ):
    total=price*items
    return total

total_cost=calculate_total(price_per_item, items_bought)
print(total_cost,'£')