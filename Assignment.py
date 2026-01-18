# # Greeting
username = input ('enter your username: ')
print ('Hello,' + username + "!!")

# # Area of the circle
circle_radius = input ('Please enter the radius of the circle: ' )
import math
circle_area = math.pi * float(circle_radius) **2
print ('The area of the circle is: ' + str(circle_area))

# # Perimeter and Area of the rectangle
rectangle_length = float(input ('please enter the length : '))
rectangle_width = float(input ('please enter the width : '))
rectangle_perimeter = (rectangle_length + rectangle_width) + (rectangle_length + rectangle_width)
rectangle_area = float(rectangle_length) * float(rectangle_width)
print ('Perimeter of the rectangle: ' + str(rectangle_perimeter))
print ('Area of the rectangle: ' + str(rectangle_area))

# # Integer Number-sum,Product,Average
num1 = int(input("Please enter first integer numbers : "))
num2 = int(input("Please enter second integer numbers : "))
num3 = int(input("Please enter third integer numbers : "))
sums = float(num1 + num2 + num3)
product = float(num1 * num2 * num3)
average = float(sums / 3)
print("The sum is: ", sums)
print("The product is: ", product)
print("The average is: ", average)

# # Mass
talents = float(input('Please enter the talents : '))
pounds = float(input('Please enter the pounds : '))
lots = float(input('Please enter the lots : '))
total_lots = talents * 20 * 32 + pounds * 32 + lots
total_in_grams = total_lots * 13.3
# print ('Total_in_grams : ' + str(total_in_grams))
total_in_kilograms = total_in_grams / 1000
# print ('Total in Kilograms : ' + str(total_in_kilograms))
print ('The weight in Modern Units :')
print (total_in_kilograms,'kilograms and', total_in_grams , 'grams')

# # Ramdom combination
import random
three_digit_code = str (random . randint(0 , 9 ))  + str (random . randint(0 , 9 )) + str (random . randint(0 , 9 ))
four_digit_code =  str (random . randint(1 , 6 )) + str (random . randint(1 , 6 )) + str (random . randint(1 , 6 )) + str (random . randint(1 , 6 ))
print ('Three digit code :' , three_digit_code)
print ('Four digit code:' , four_digit_code)


