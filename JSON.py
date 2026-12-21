import json

x = '{ "name": "John", "age": 30, "city": "New York"}'

y = json.loads(x)

print(y["name"])
print(y["age"])
print(y["city"])


thedict = {
  "name": "John",       
  "age": 30,
  "city": "New York"
}

z = json.dumps(thedict)

print(z)
