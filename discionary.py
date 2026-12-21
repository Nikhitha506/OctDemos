employee = [{
    "name": "John",
    "age": 30,  
    "department": "HR",
    "email": "john@example.com"
},
{
    "name": "Kushi",
    "age": 3,  
    "department": "CEO",
    "email": "Kushi@example.com"
},
{
    "name": "Nikki",
    "age": 30,  
    "department": "Developer",
    "email": "Nikki@example.com"
},
{
    "name": "Kumar",
    "age": 35,  
    "department": "Testing",
    "email": "Kumar@example.com"
}
]

myemployee = {
  ""
}

x = 1000
if x > 10:
  print(x)
  for emp in employee:
    x = x + 500
    print(x)
    print("Name:",emp["name"])
       
else:
  print("Employee count is less than 10")

thisdict = { 
   
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict["model"]
print(x)

x = thisdict.keys()
print(x)


car = [{ 
   
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "color": "red"
},
{
    "brand": "BMW",
    "model": "X5",
    "year": 2020,
    "color": "black"
},
{
    "brand": "Audi",
    "model": "A4",
    "year": 2019,
    "color": "white"
}


]

# for x in car:
    # print(x["brand"])
    # print(x["model"])
    # print(x["year"])
    # print(x["color"])


for x,y in car[0].items():
  print(x,y)

