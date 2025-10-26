num=(0,1,2,3,4,5)
mylist=[x for x in num if x%2==0]
print(mylist)





list=(1,2),(4,5)
mylist=[x for sublist in list for x in sublist]
print(mylist)





string="hello,honey"
vow=[char for char in string if char.lower()in 'aeiou']
print(vow)




listoftuple=[("hafsa",19),("shreya",18),("afee",18)]
mylist={name:age for name,age in listoftuple}
print(mylist)







list=["ipad","laptop","tablet"]
leng=[len(word) for word in list]
print(leng)


