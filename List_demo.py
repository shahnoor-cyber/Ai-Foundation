list=[12,45,78,88,33]
print("First item",list[0])
print("last item",list[-1])
print("length",len(list))
list.append(100)
list[2]=0
print("after changes",list)
print("middle three",list[1:4])