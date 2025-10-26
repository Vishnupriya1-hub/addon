#joining
name=[("hafsa",95.5),
       ("afeefa",100),
       ("vishnu",89.6)]
#printing the orginal tuple list
print("the orginal tuple list is "+str(name))
#join()=to join element + list comprehension
abc=[",".join(map(str,mytuple))for mytuple in name]
# the joined result is
print("the joined result is",abc)





fruits=("apple","strawberry","banana","cherry","kiwi")
newlist=[]# emptylist
for x in fruits:
   if "z" in x:
      newlist.append(x)
print(newlist)
    