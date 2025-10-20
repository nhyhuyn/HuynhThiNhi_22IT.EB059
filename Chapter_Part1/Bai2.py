print('Yêu cầu bài 2 là in host-chuỗi các kí tự sau @')
data = 'minhnhutvh@gmail.com'
print('Chuỗi: '+data)
position=data.find("@")
print("host: "+data[position+1:])