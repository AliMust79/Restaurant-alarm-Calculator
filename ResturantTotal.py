# Part1_ Lunch Cost Calculator

Main_Meal = float(input("Enter the charge for the food:"))
Tip = Main_Meal*0.20
Sales_Tax = Main_Meal*0.08
Total_Price = Main_Meal+Tip+Sales_Tax
print(f"Main Meal: ${Main_Meal: 0.2f}")
print(f"Tip (20%): ${Tip: 0.2f}")
print(f"Sales Tax (7%): ${Sales_Tax: 0.2f}")
print(f"Total Price ($): ${Total_Price: 0.2f}")



# PArt2_ 24Hour Alarm Clock Calculator

Current_Time= int(input("Enter the current time (0-23):"))
Hours_To_wait= int(input("Enter the number of hours to wait:"))
Alarm_Time= (Current_Time+ Hours_To_wait)%24
print(f"The alarm will go off at {Alarm_Time}")
