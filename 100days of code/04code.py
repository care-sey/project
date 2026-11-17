print("=== BMI CALCULATOR ===\n")

#users inputs
users_height = float(input("What is your height(cm)?: "))
users_weight = float(input("what is your weight(kg)?: "))


converted_height = users_height / 100

calculated_bmi = users_weight / (converted_height **2)

print(calculated_bmi: .2f)

if calculated_bmi < 18.5:
    print("Unserweight")
elif calculated_bmi >= 18.5:
    print("Normal")
elif calculated_bmi >= 25:
    print("Overweight")
else:
    print("obese")   