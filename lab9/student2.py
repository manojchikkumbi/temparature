def get_student_details():
    return {
        "name": "Kiran",
        "reg_no": "REG102",
        "total": 45
    }

def display_details(student):
    print("\n====== EXAM RESULT ======")
    print("Name:", student["name"])
    print("Register No:", student["reg_no"])
    print("Total Marks:", student["total"])

    if student["total"] < 50:
        print("Result: FAIL")
    else:
        print("Result: PASS")

    print("=========================")

if __name__ == "__main__":
    student = get_student_details()
    display_details(student)
