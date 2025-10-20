from math import sin 
print('Đây là chương trình tính diện tích tam giác với 3 cạnh và 3 góc cho trước.')
ab, ac, bc = map(int, input('nhập lần lượt chiều dài cạnh ab, ac, bc: ').split())
#map(int, chuỗi): tách chuỗi thành các phần tử riêng biệt sau đấy gán cho ab, ac, bc
#s.split(): phân tách chuỗi thành 1 list dựa vào dấu cách 
print('ab=', ab,' ac=', ac,' bc=',bc)
a, b, c = map(float, input("Nhập lần lượt 3 góc A, B, C của tam giác (độ rad): ").split())
print('A=', a, 'B=', b, 'C=', c)
S= float(bc*sin(a)/2 )
# = ac*sin(b)/2 = ab*sin(c)/2 
print('Diện tích tam giác là: ', S)