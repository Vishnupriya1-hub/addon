# class dog:
#     def __init__(self,name,breed,age):   
#         self.name = name
#         self._breed = breed
#         self._age = age
#     def get_info(self):
#         return f"name: {self.name},Breed: {self._breed},Age:{self._age}"
#     def get_age(self):
#         return self._age
#     def set_age(self,age):
#         if age > 0 :
#             self._age = age
#         else:
#             print("invalid age")
# dog = dog("buddy,labrador,3")
# print(dog.name)
# print(dog._breed)
# print(dog.get_age())
# dog.set_age(5)
# print(dog.get_info())

# inheritance

# class dog :
#     def __init__(self,name):
#         self.name = name
#     def display_name(self):
#         print(f"dog's name:{self.name}")
# class labrador(dog):
#     def sound(self):
#         print("labrador woofs")

# class guidedog(labrador):
#     def guide (self):
#         print(f"{self.name}guides the way!")

# class friendly :
#     def greet(self):
#         print("friendly!")
# class GoldenRetriever(dog,friendly):  
#     def sound(self):
#         print("Golden Retriever Barks")


# lab = labrador("Buddy")
# lab.display_name()
# lab.sound()

# guide_dog = guidedog("Max")
# guide_dog.display_name()
# guide_dog.guide()

# retriever = GoldenRetriever("Charlie")
# retriever.display_name()
# retriever.greet()
# retriever.sound()        