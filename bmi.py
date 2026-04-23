height = float(input("Enter your height in m: "))

weight = float(input("Enter your weight in kg: "))

BMI = weight / height**2

print("Your BMI is", BMI)


if BMI<=19:
    print("underweight")
elif BMI<=25:
    print("normal")
elif BMI<=30:  
    print("fat")
elif BMI<=35:
    print("workout")
else:
    print("get on a diet")    