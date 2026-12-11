weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

if height > 0 and weight > 0:
    bmi = weight / (height * height)
    print("Your BMI:", round(bmi, 2))
else:
    print("Invalid input!")
