# class Dog:
#     species = "Canine"  

#     def __init__(self, name, age):
#         self.name = name  
#         self.age = age  
# dog1 = Dog("buddy",3)
# dog2 = Dog("charlie" , 5)

# print(dog1.name,dog1.age,dog1.species)
# print(dog2.name, dog2.age,dog2.species )
# print(Dog.species)



# class Dog:
#     species = "canine"


#     def __init__(self , name, age):
#          self.name = name
#          self.age = age
# dog1 = Dog("Buddy", 3)
# dog2 = Dog("charlie", 5)
# print(dog1.species)
# print(dog1.name)
# print(dog2.name)
# dog1.name = "Max"
# print(dog1.name)
# Dog.species = "Feline"
# print(dog1.species)
# print(dog2.species)




# class GuideDog(Labrador):
#     def guide(self):
#         print(f"{self.name} guides the way!")

# class Friendly:
#     def greet(self):  
#         print("Friendly!")


# class GoldenRetriever(Dog, Friendly):  
#     def sound(self):
#         print("Golden Retriever barks")


# lab = Labrador("Buddy")
# lab.display_name()
# lab.sound()

# guide_dog = GuideDog("Max") 
# guide_dog.display_name()
# guide_dog.guide()

# retriever = GoldenRetriever("Charlie")  
# retriever.display_name()
# retriever.greet()  
# retriever.sound()





# # class Calculator:
# #     def add(self, a, b=0, c=0):
# #         return a + b + c  


# # dogs = [Dog(), Labrador(), Beagle()]
# # for dog in dogs:
# #     dog.sound()  



# # calc = Calculator()
# # print(calc.add(5, 10))  
# # print(calc.add(5, 10, 15))  class Dog:
# #     def sound(self):
# #         print("dog sound") 
# # class Labrador(Dog):
# #     def sound(self):
# #         print("Labrador woofs")  

# # class Beagle(Dog):
# #     def sound(self):
# #         print("Beagle Barks")

   




#comparison operators in python

# a = 9
# b = 5
# c = 9


# print(a == b)
# print(a == c)




# inequality operators

# a = 9
# b = 5
# c = 9
# print(a != b)
# print(a != c)




# greater than




# a = 9
# b = 5

# print(a > b)
# print(b > a)





# less than



# a = 9
# b = 5
# print(a < b)
# print(b < a)



# greater than or equal to


# a = 9
# b = 5
# c = 9


# print(a >= b)
# print(a >= c)
# print(b >= a)




# less than or equal to 



# a = 9
# b = 5
# c = 9


# print(a <= b)
# print(a <= c)
# print(b <= a)




# chaining comparison operators


# a = 5

# print(1 < a < 10)
# print(10 > a <= 9)
# print(5 != a > 4)
# print(a < 10 < a*10 == 50)




# explicit line continuation


# text = "A Computer Science portal\
# for geeks. It contains well written, well \
#  thought and well explained \
#  computer science and programming \
#   articles"
# print('\n Initializing a text using\
#     the Explicit multi-line statement', text)


# add = 50 + \
#     40 - \
#     52

# print('\n Initializing a mathematical expression\
#     using the Explicit multi-line statement', add)



#using paranthesis



# g = (f"geeks"
#      f"for"
#      f"geeks")
# print(g)


# list = [5,
#         4, 3, 2, 1
#         ]

# print()
# print('Initializing a list using the\
#  Implicit multi-line statement', list)


# add = (50 +
#        40 -
#        52)
# print()
# print('Initializing a mathematical expression\
#  using the Explicit multi-line statement', add)


# using triple quote



# g = """geeks
# for
# geeks"""

# print(g)
# print()
# print(f"escape charactor: {g!r}")


# python local variable

# def greet():
#     msg = "hello from inside the function!"
#     print(msg)
# greet()  

# python global variable

# msg = "Python is awesome!"

# def display():
#     print("Inside function:", msg)

# display()
# print("Outside function:", msg)


#     print("Inside Function", s)


