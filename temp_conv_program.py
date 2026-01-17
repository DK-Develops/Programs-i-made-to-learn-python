unit = input("What is the unit of the temperature (F or C): ")
temperature = float(input("What is the temp: "))

if unit == "F":
    temperature = (temperature - 32)/(9/5)
    unit = "C"
    print (f"Your temperature is {round(temperature, 2)} {unit}")

elif unit == "C":
    temperature = 9/5 * temperature + 32
    unit = "F"
    print(f"your temperature is {round(temperature, 2)} {unit}")

else:
    print(f"Your {unit} is not valid")