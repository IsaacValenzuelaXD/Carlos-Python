celsius = [0.0, 25.0, 37.5, -10.0]

fahrenheit = []

for c in celsius:
    f = (c * 9 / 5) + 32
    fahrenheit.append(f)

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)
