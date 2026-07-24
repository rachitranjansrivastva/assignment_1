def convert_temperature(temperature, unit):
    if unit == 'F':
        result = (temperature - 32) * 5 / 9
    elif unit == 'C':
        result = (temperature * 9 / 5) + 32
    else:
        return "Invalid unit. Please enter 'F' or 'C'."

    return round(result, 2)
print(convert_temperature(100, 'F'))
print(convert_temperature(37, 'C'))
print(convert_temperature(0, 'C'))
print(convert_temperature(50, 'K'))