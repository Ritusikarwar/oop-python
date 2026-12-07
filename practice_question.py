#question 2
#instance attribute: the variable that can't be accessed by every object of that class
#it is defined with the help of constructors 
# class vehicle():
#     def __init__(self,max_speed,mileage):
#         self.max_speed=max_speed
#         self.mileage=mileage
# obj=vehicle(200,18)
# print(f"vehicle max speed is:{obj.max_speed} kms, vehicle mileage is:{obj.mileage}")


#question 3
# class rectangle:
#     def __init__(self,l,w):
#         self.length=l
#         self.width=w
#     def area(self):
#         area=self.length*self.width
#         return area
#     def per(self):
#         sum=self.length+self.width
#         per=2*sum
#         return per
# obj=rectangle(30,20)
# print("area=",obj.area())
# print("per=",obj.per())


#question 4
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def avg(self):
        avg=sum(self.marks)/len(self.marks)
        return avg

obj=Student("alice",[20,20,20,20])
print(obj.avg())