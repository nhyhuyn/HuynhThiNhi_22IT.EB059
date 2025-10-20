print('Cho chuỗi: minhnhutvh@gmail.com Sat Jan 5 09:14:16 \nYêu cầu in host')
data ='minhnhutvh@gmail.com Sat Jan 5 09:14:16'
start_position = data.find('@')
end_position = data.find(' ')
print('host: ' + data[start_position:end_position])