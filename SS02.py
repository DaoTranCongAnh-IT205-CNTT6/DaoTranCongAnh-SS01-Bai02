# phân tích lỗi: 
# nguyên nhân lỗi: đoạn weight = input('Nhập cân nặng của bạn: ') -> weight là chuỗi, khi thực hiện phép tính toán sẽ sai
# đặc điểm của input là nó luôn trả về một chuỗi, 
# code vẫn chạy là vì python sẽ tự động chuyển weight thành chuỗi d63 nối vào câu

# sửa lỗi: chuyển weight thành kiểu dữ liệu float để có thể thực hiện phép tính toán được
print('-- Hệ thống nhập chỉ số sinh tồn --')
name_patient = input('Nhập tên bệnh nhân: ')
weight = float(input('Nhập cân nặng bệnh nhân:'))

print('-- Kiểm tra dữ liệu lưu trữ --')
print('Bệnh nhân:', name_patient)
print('Cân nặng:', weight)

print('cảnh báo - kiểu dữ liệu của cân nặng là: ', type(weight))