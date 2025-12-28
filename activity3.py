height = float(input("Please Enter Your Height In Meter:"))
weight = float(input("Please Enter Your Weight In KG:"))

BMI = weight / (height*height)
print("Your BMI is: ", BMI)

if BMI <= 18.4:
    print("You are underweight.")
elif BMI <= 24.9:
    print("You are healthy.")
elif BMI <= 29.9:
    print("You are overweight.")
elif BMI <= 34.9:
    print("You are severely overweight.")
elif BMI <= 39.9:
    print("You are obese.")
else:
    print("You are severely obese.")