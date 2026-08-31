# This is my first Python programming assignment
# Author: write your name here
# Date: write today's date here

name = input("What is your name? ")
my_id = '{:08d}'.format(int(input("What is your id? ")))
two_decimals = '{:.2f}'.format(int(my_id))
binary = '{:b}'.format(int(my_id))
hexa = '{:X}'.format(int(my_id))

first_int = int(my_id)
last_int = int(my_id) % 10

while first_int >= 10:
    first_int //= 10

print("Hello,", name)
print(f"Hello, Name: {name}, Student Id: {my_id},\n"
      f"Two Decimals: {two_decimals},\n"
      f"Binary: {binary},\n"
      f"Hexadecimal: {hexa},\n"
      f"First Int: {first_int}, Last Int: {last_int}\n"
      f"First Int + Last Int: {first_int+last_int}")