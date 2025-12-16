weight = float(input("Enter your weight in kilograms: "))
height = float(input("Entefr uour height in metres: "))

body_mass_index  = weight / (height * height)
print(body_mass_index)

if(body_mass_index < 18.5):
    print("Underweight")

if(body_mass_index > 18.49 and  bodyMassIndex < 25.0):
    print("Healthy")

if(body_mass_index > 24.9 and  bodyMassIndex < 30.0):
    print("Overweight")    

if(body_mass_index  > 29.9):
    print("Obesity")




