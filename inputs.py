
# print("lets take input and print it")

# name = input("enter yourname: ")

# print ("Hi " + name + ", welcome to the program!")

# print(f"Hi {name}, welcome to the program!")

def process_lower(FileInput):
    print("I am processing the file in lower case")
    lowerCase_content = FileInput.lower()
    return lowerCase_content

def process_upper(FileInput):
    print("I am processing the file in upper case")
    upperCase_content = FileInput.upper()
    return upperCase_content

fileName = input("Enter the file Name :")
file = open(f"{fileName}","r")

#read the content of the file

content= file.read()

# print("Raw content :", content)

result = process_lower(content)

# print("lowercase content :", result)

if len(content) > 100:
    result = process_upper(content)
    print("uppercase content :", result)
else:
    result = process_lower(content)
    print("lowercase content :", result)


fileName =input("Enter the file Name :")  
file = open(f"{fileName}","r")

content= file.read()

