a = 10
b = 20
c = a + b
print(c)

def  student_marks(name,maths,english,science):
    total = maths+english+science
    result = total/3
    return name,result

name,result = student_marks("nikki",89,94,99)

#esult = student_marks("nikki",89,94,99)
print(name,  "you got scored the percentage is :" , result)
    