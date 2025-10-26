#dictionary
#unordered set of key value pairs
# associative array
mydict={201:"rahul",202:"swetha",203:"zera"}
print(mydict)

mydict2={101:"car","fruits":"grapes"}
print(mydict2)




empdict={}
print(empdict)


#creating dictionary with each item as a pair
empdict=dict([(1,'car') ,(2,'truck') ,(3,'jeep')])
print(empdict)
print(empdict[2]) #acessing using key value
print(empdict.get(3)) # acessing using get()


#creating a nested dictionary
dict={'car':{1:"alto",2:"wagnor",3:"benz"},'bus':{1:"benz",2:"leyland"}}
# acessing the nested dictionary value
print(dict["car"][2])
#deletion using del keyword
del(dict["car"][2])
print(dict)


#pop method
mydict.pop(201)
print(mydict)



