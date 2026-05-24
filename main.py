#Excercise 2:
name=input("Enetr ypur nome: ")
print("Hello ",name)

#Excercise 3:
hours=float(input("Enter hours worked: "))
rate=float(input("Enter your hourly rate: "))
print("Gross pay: ", round(hours * rate, 2))

#Excercise 5:
Celsius=float(input("Enter temperature in Celsius: "))
rounding=int(input("Accuracy: Enter number of decimal places to round to: "))
print("Temperature in Fahrenheit: ", round((Celsius * 9/5) + 32, rounding))