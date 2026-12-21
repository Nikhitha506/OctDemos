list1 = [1, 2, 3, 4, 5]
list2 = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
list2.pop()
print("list after pop :", list2)

list3 = [1,"apple",True, 3.14]

#print last item in the list
print(list2[-1])

#print third , fourth and fifth  item in the list(range of index 2 to 4)
print(list2[2:5])

#print the type of the first item in the list3 
print(type((list3)[0]))

#print the length of the list3
print(len(list3))

#This example returns the items from the beginning to, but NOT including, "kiwi":
print(list2[:4])

#This example returns the items from "cherry" to the end:

print(list2[2:])

#Change the fourth item:
list2[3] = "grapes"
print(list2)

#chnage the range of the ite values
list2[1:3] =["blueberry", "strawberry"]
print(list2)

#add the new item to the list
list2.insert(2,"watermelon")
print(list2)

# extend the list by adding all items from another list
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print("extended list :", thislist)

#Add elements of a tuple to a list:

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print("extended list with tuple :", thislist)

thislist1 = {"banana","orange","mango","kiwi"}
thislist1.remove("orange")
print("list after removing orange :", thislist1)
print("length of the list after removing orange :", thislist1)
thislist1.pop()
print("list after pop :", thislist1)
