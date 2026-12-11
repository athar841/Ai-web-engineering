# Weather advice

temperature_in_c = int(input("Enter temperature in °C:"))

advice = None

if temperature_in_c < 10:
    advice = "Cold, wear a jacket"
elif 10 <= temperature_in_c <= 25:
    advice = "Pleasant"
elif 26 <= temperature_in_c <= 35:
    advice = "Warm"
else:
    advice = "Very hot, stay hydrated"

print(advice)
