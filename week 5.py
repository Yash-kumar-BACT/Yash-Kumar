# part D

#grade calculator
 
marks = int(input('Enter marks: '))
if 90 <= marks <= 100:
    print('A')
elif 75 <= marks <= 89:
    print('B')
elif 60 <= marks <= 74:
    print('C')
else:
    print('D')

# Positive Negative or Zero

number = float(input('Enter a number: '))
if number > 0:
    print('Positive')
elif number < 0:
    print('Negative')
else:
    print('Zero')

# Time Of Day

hour = int(input('Enter current hour (0-23): '))
if 0 <= hour <= 11:
    print('Morning')
elif 12 <= hour <= 17:
    print('Afternoon')
elif 18 <= hour <= 23:
    print('Evening')
else:
    print('Invalid time')

# BMI Category

bmi = float(input('Enter BMI: '))
if bmi < 18.5:
    print('Underweight')
elif bmi < 25:
    print('Normal')
elif bmi < 30:
    print('Overweight')
else:
    print('Obese')

# Ticket Price Checker

age = int(input('Enter age: '))
if age < 5:
    print('Free')
elif age <= 12:
    print('Child ticket')
elif age <= 64:
    print('Standard ticket')
else:
    print('Senior ticket')

# traffic-light helper 

color = input('Enter traffic light color: ').strip().lower()
if color == 'red':
    print('Stop')
elif color == 'yellow':
    print('Ready')
elif color == 'green':
    print('Go')
else:
    print('Invalid color')

# loan approval decision 

income = float(input('Enter annual income: '))
if income < 40000:
    print('Not eligible')
elif income < 70000:
    print('Review needed')
else:
    print('Eligible')

