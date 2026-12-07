name = input("enter the name:")
age = input("enter the age:")
collage = input("enter the college:")
course = input("enter the course:")
hobby = input("enter the hobby:")
print("------------------------------")
print("---------INTRO CARD-----------")
print("name:", name)
print("age:", age)
print("college:", collage)
print("course:", course)
print("hobby:", hobby)
print("------------------------------")
print("===== CONVERTER MENU =====")
print("1. Kilometer to Meter")
print("2. Meter to Kilometer")
print("3. INR to USD")

choice = int(input("Enter your choice: "))

if choice == 1:
    km = float(input("Enter kilometers: "))
    print("Meters =", km * 1000)

elif choice == 2:
    m = float(input("Enter meters: "))
    print("Kilometers =", m / 1000)

elif choice == 3:
    inr = float(input("Enter amount in INR: "))
    usd = inr / 85
    print("USD =", round(usd, 2))
    print("(Example rate: 1 USD = 85 INR)")

else:
    print("Invalid choice!")
