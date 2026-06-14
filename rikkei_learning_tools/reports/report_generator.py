from utils.score_utils import calculate_average
from datetime import datetime
from colorama import Fore, init

init(autoreset=True)

def classify(avg):
    if avg >= 8:
        return "Giỏi"
    if avg >= 6.5:
        return "Khá"
    if avg >= 5:
        return "Trung bình"
    return "Yếu"

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")

    for i, r in enumerate(records, 1):
        avg = calculate_average(r["scores"])
        print(f"{i}. [{r['student_id']}] {r['name']} | Điểm: {r['scores']} | ĐTB: {avg:.2f} - {classify(avg)}")

    print("---------------------------------")

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    pass_c = 0
    fail_c = 0

    for r in records:
        avg = calculate_average(r["scores"])
        if avg >= 5:
            pass_c += 1
        else:
            fail_c += 1

    now = datetime.now()

    text = f"""
TIME: {now}
TOTAL: {total}
PASS: {pass_c}
FAIL: {fail_c}
"""

    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")