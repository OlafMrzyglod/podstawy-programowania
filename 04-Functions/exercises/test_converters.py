import converters

print('### Test converters')
print(f'Three meters is {converters.m_to_cm(3)}cm')


print(f'532cm = {converters.cm_to_m(532)}m')
print(f'2.54cm = {converters.cm_to_inches(2.54)} inches')
print(f'170cm = {converters.cm_to_inches(170):.2f} inches')
print(f'5 feet and 7 inches = {converters.feet_inches_to_cm(5, 7)}cm')
