x=1
y=5.5
z=10j
#convert from int to float
a=float(x)
#convert from float to int
b=int(y)
#convert from int to complex
c=complex(z)
print(a)
print(b)
print(c)
print(type(a))
print(type(b))
print(type(c))

#initializing the string
#int(a,base)#float()
d="10011001"
c=int(d,2) #=>conversion of string to binary digit,base 2 numbering system
print("after the conversion",c)
de=float(d)
print("after the conversion",de)



#command line arguments
import sys
print(len(sys.argv)) #length of the argument
for x in sys.argv:
    print(x)
    


    
      
      

