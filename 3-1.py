
import math
kwh = int(input('kWh produced? '))
kg = kwh * 0.89
b = kg / 0.050
b = math.ceil(b)
print(b)
