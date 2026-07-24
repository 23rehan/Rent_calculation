#I make the project that calulate the our 3 friends rent & others charges
# that divide and exect amounts.
# i make python project that solve this problem that how much pay 1 guy 

rent=int(input("Enter the total rent"))
food = int(input("Enter the food orders & snacks"))
Electricity = int(input("Electricity units spends"))
Price = int(input("what's charge price in your society?"))
total_amount = rent+food+Electricity*Price
print(f"The total amount  {total_amount} rupees")
total_person = int(input("Enter the person how living in your room"))
real_amount = total_amount/total_person
print(f"The one person will pay only {real_amount}")


