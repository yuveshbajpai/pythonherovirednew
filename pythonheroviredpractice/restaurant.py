def calculate_restaurant_bill(meal_cost):

    service= (10*meal_cost)/100
    amount_after_service = service+meal_cost
    tax = (5*amount_after_service)/100

    tip = (5*amount_after_service)/100

    total_bill = amount_after_service+tax+tip

    print(f"Meal Cost: {meal_cost}")
    print(f"Service Charge (10%): {service}")
    print(f"Amount after Service: {amount_after_service}")
    print(f"Tax (5%): {tax}")
    print(f"Tip (5%): {tip}")
    print(f"Total Bill: {total_bill}")
    
    return total_bill

amount = float(input("Enter the cost : "))

print( f"Return : {calculate_restaurant_bill(amount)} ")

#Enter the cost : 2000
# Meal Cost: 2000.0
# Service Charge (10%): 200.0
# Amount after Service: 2200.0
# Tax (5%): 110.0
# Tip (5%): 110.0
# Total Bill: 2420.0
# Return : 2420.0 