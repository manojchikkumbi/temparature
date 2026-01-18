def get_student_details():
    name = "Anita"
    roll = "23"
    marks = {
        "Maths": 78,
        "Science": 45,
        "English": 60
    }

    print("Student Name:", name)
    print("Roll Number:", roll)

    for sub, mark in marks.items():
        print(sub, ":", mark)
        if mark < 50:
            print("Warning:", sub, "is below 50")


if __name__ == "__main__":
    get_student_details()
