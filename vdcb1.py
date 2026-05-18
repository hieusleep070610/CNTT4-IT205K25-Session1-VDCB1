print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bênh nhân:')
age = int(input('Mời bạn nhập tuổi:'))
symptom = input('Mời bạn nhập triệu chứng bênh:');

#print('-- PHIẾU KHÁM BỆNH')
#print('Tên bênh nhân:',symptom)
#print('Tuổi:', name_patient)
#print('Triệu chứng:',age)

# Lý do dữ liệu in sai là truyền sai biến 

# tên bệnh nhân lại truyền biến lưu trữ triệu chứng
# Tuổi lại nhận tên bệnh nhân
# triệu chứng nhận tuổi

# Sửa

print('-- PHIẾU KHÁM BỆNH')
print('Tên bênh nhân:',name_patient)
print('Tuổi:', age)
print('Triệu chứng:',symptom)