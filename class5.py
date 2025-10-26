# ///////
name=[("hafsa",95.5),
                    ("sudheesh",100), 
                    ("sravan",80.6)]
a=[] #empty list creation 
for index,tuple in enumerate(name): 
           a.append (name[index]) 
    #loop through the list 

for x in a:
          for y in x:
            print(y)
            print()


