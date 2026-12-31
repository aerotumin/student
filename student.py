
try:
    # بخش الف: ثبت اطلاعات چهار دانشجو
    students = []

    for i in range(4):
        name = input(f"Enter student {i+1} name: ")
        status = input("Enter attendance (Present/Absent): ")

        students.append(name + "-" + status + "\n")

    # ذخیره اطلاعات در فایل
    with open("attendance.txt", "w") as file:
        file.writelines(students)

    print("\nAttendance saved successfully!")

    # بخش ب: خواندن اطلاعات فایل
    with open("attendance.txt", "r") as file:
        content = file.read()

    # شمارش تعداد دانشجویان
    count = len(content.splitlines())

    # نمایش اطلاعات
    print("\nAttendance List:")
    print(content)

    print("Number of students:", count)

# بخش ج: مدیریت خطاها
except FileNotFoundError:
    print("Error: File not found!")

except PermissionError:
    print("Error: Permission denied!")

except OSError:
    print("Error: Problem working with the file!")

except Exception as e:
    print("An error occurred:", e)
