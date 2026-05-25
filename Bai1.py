#1 phân tích lỗi: các phương thức upper(),lower(),strip(),title() là các phương thức chỉ thay đổi định dạng hiển thị của chuỗi chứ không thay đổi trực tiếp giá trị của biến 
#cách xử lý có hiệu lực mỗi khi in ra thì gắn thêm các phương thức vào sau biến lưu chuỗi đó hoặc tạo ra một biến khác lưu trữ giá trị này kèm theo các phương thức này
# sửa lỗi
student_name = " nguYEn vAn a"
student_code = " rk-001-python"
email = "STUDENT01@GMAIL.COM"
clean_student_name = student_name.strip().title()
clean_student_code = student_code.strip().upper()
clean_email = email.strip().lower()
print("Ho ten:", clean_student_name)
print("Mã học viên:", clean_student_code)
print("Email:", clean_email)