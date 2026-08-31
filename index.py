# This is Assignment #3
# Author: Noa Mandorf
# Date: 08/31/2026


highway_number = int(input('Enter Highway Number:'))

def direction(interstate):

    if interstate % 2 == 0:
        return 'Highway runs east/west'
    else:
        return'Highway runs north/south'


if 0 < highway_number < 100:
    print(f'Interstate 80. {direction(highway_number)}')
elif 100 <= highway_number < 1000:
    print(f'Interstate {highway_number} is an auxiliary highway serving I-{highway_number % 100}. {direction(highway_number)}')
else:
    print('Invalid highway number.')
