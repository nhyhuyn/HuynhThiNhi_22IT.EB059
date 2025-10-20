from math import sqrt
print('Đây là chương trình tính diện tích tam giác đều')
a=float(input('Nhập vào cạnh của tam giác: '))
print('Diện tích tam giác đều có cạnh', a, 'là: ', round(a*a*sqrt(3)/4, 2))