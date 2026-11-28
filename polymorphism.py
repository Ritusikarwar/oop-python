# class Classroom:
#     def __init__(self,name):
#         self.name=name
#     def attendance(self):
#         print("present i am very much present")

# class Student(Classroom):
#     def attendance(self):
#         print("Student is present in the class")

# s=Student("Ritu")
# s.attendance()


# class Parent:
#     def __init__(self, num):
#         self.__num = num

#     def get_num(self):
#         return self.__num


# class Child(Parent):
#     def __init__(self, val, num):
#         self.__val = val

#     def get_val(self):
#         return self.__val


# son = Child(100, 10)
# print("Child: Val:", son.get_val())
# print("Parent: Num:", son.get_num())

#super() function working 
class Cake:
    def __init__(self, flavor,price):
        self.flavor=flavor
        self.price=price
    def buy(self):
        print("Booking a cake of flavor",self.flavor)
class ChocolateCake(Cake):
    def buy(self):
        print("buying a chocolate cake.")
        super().buy()
s=ChocolateCake("white forest",650)
s.buy()
