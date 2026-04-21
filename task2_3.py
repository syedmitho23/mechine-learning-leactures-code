students = ['   ali' , 'hsn    ' , 'drn','faisal  ', 'sami']
marks = [50 ,40 ,70,80,90]

new_students = [student.strip().upper for student in students]

print(new_students)

for result in zip(new_students , marks):
    if result[1]>= 50:
        print(f"{result[0]} is passed with marks {result[1]}")
    else:
        print(f"{result[0]} is failed with marks {result[1]}")
