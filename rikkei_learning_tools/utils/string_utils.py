def normalize_student_names(records):
    for r in records:
        name = " ".join(r["name"].strip().split())
        r["name"] = name.title()
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")