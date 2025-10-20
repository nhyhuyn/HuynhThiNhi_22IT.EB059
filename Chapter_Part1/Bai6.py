'''Viết chương trình tính thể tích hình trụ V = πr2h với r là bán kính của mặt đáy,
 h là chiều cao của hình trụ, và π là hằng số pi. Với r và h nhập vào từ bàn phím.'''
from math import pi
print('Đây là chương trình tính thể tích hình trụ')
r = float (input(' Hãy nhập bán kính mặt đáy: '))
h = float (input ('Hãy nhập chiều cao hình trụ: '))
#Cách 1: 
print ('Thể tích hình trụ là: V=', (pi*r*r*h))
#Cách 2:
print ('Thể tích hình trụ là: V=' + str(pi*r*r*h))
#Cách 3:
print (f'Thể tích hình trụ là: V={pi*r*r*h}')
