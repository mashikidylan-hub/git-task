#Student Performance System
menu = """===== Student Performance System =====
1. Add student and marks
2. View all students
3. Calculate class average
4. Show top student
5. Save report to file
6. Exit"""

#Options
while True:
    print(menu)
    option = int(input("Select an option (1-6)"))
    if option in [1, 2, 3, 4, 5, 6]:
        break
    else :
     print("Please select between option 1 to 6")

#Option 1 - Add student marks
if option == 1:
 students = []
 name = input("Type Student's Name")
 mark_math = int(input(f"Enter {name}'s MATHS mark"))
 mark_eng = int(input(f"Enter {name}'s ENGLISH mark"))
 mark_sci = int(input(f"Enter {name}'s SCIENCE mark"))
 students.append([name, mark_math, mark_eng, mark_sci])
 print("Student added succsfully")