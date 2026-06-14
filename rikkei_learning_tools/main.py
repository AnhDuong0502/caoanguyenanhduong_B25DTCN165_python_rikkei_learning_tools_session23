from data.students import student_records
from reports.report_generator import display_student_scores, export_learning_report
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code

if __name__ == "__main__":
    
    while True:
        print("""
===== RIKKEI ACADEMY =====
1. Xem danh sách sinh viên
2. Chuẩn hóa tên
3. Sinh mã bài tập
4. Xuất báo cáo
5. Thoát
""")

        c = input("Chọn: ")

        if c == "1":
            display_student_scores(student_records)

        elif c == "2":
            normalize_student_names(student_records)

        elif c == "3":
            print(generate_assignment_code())

        elif c == "4":
            export_learning_report(student_records)

        elif c == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")
