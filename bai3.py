


# Phân tích input/output là kiểu dữ liệu của tên bệnh nhân là str , còn tuổi bệnh nhân là int
# Trước tiên giải pháp sử dụng cấu trúc điều kiện if elif else thì các điều kiện phải thỏa mãn với nhau
# Viết Pseudocode thì trước tiên mình phải duyệt qua những lỗi khi cho input vào nhưng khoảng trắng và quá tuổi



name_patient = input('Nhập họ và tên bệnh nhân:')
age_patient = int(input('Nhập tuổi bệnh nhân:'))


if name_patient == '':
    patient_result = 'LỖI: Tên không hợp lệ'
elif age_patient < 0 or age_patient > 150:  
    patient_result = 'Tuổi nằm ngoài phạm vi con người ( 0 - 150 )'
elif age_patient < 6: 
    patient_result = 'ƯU TIÊN: Bệnh nhi - Chuyển thắng phòng khám Nhi'
elif age_patient > 80:
    patient_result = 'ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn , chuyển phòng khám Lão khoa'
else: 
    patient_result = 'KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sản'



print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print(f"Họ và tên: {name_patient}")
print(f"Tuổi: {age_patient}")
print(f"Kết quả phân luồng: {patient_result}")