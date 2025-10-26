#unordered collection
#mutable
#set
#creating empty set using set()
car=set()
#adding values to set using add()
car.add("alto")
print(car)
car.add("wagnor")
car.add("benz")
print(car)
bus={"asok","benz"}
#update{}
car.update(bus)
print(car)
#remove set items
#remove() 
#discard()
#pop()=remove random item
car.remove("alto")
print(car)


car.discard("nano")
print(car)


x=car.pop()
print(x)
print(car)


#boolean true or false
print(10>9)
print(10==9)