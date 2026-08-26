#Lemonade Stand Calculator
def greet( ):
    print("Hello User")
    print("Lemonade stand")

greet( )

price_per_cup=float(input("Enter the price of cups in POUNDS(£):"))
cups_sold=int(input("Enter the number of cups sold:"))

def calculate_total( price , cups ):
    total=price*cups
    return total

total_cost=calculate_total(price_per_cup, cups_sold)
print (total_cost,'£')