def caluclator(price,quality,discount):
    total = price*quality
    print(total)
    discounted_price = total - discount
    return discounted_price


discounted_price = caluclator(100,5,50)
print("The discounted price is : ",discounted_price)



def student_marks(name,maths,science,social):
    total = maths+science+social
    print(total)
    avarageresult = total/3
    return name ,avarageresult
 
     
name,avarageresult = student_marks("nikki",99,89,96)

print(name ,"your avareage result percentage scored is : ", avarageresult)



