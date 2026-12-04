# list = [18,34,56,67,76]
# list.insert(2,50)

# #append example

# list = [18,34,56,67,76]
# list.append(40)
# print(list)

# fruits =["banana","mango","orange","apple"]
# list.pop(1)

list1 = [1,2,3,1,4,5,2]
list2 = []
for i in list1:
    if i not in list2:
        list2.append(i)
        print("original elements:",list2)

# cart = ["shoes", "watch"]
# item = "watch"

# if item not in cart:
#     cart.append(item)
# else:
#     print("Already in cart")