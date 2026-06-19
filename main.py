# class Animal():
#     def __init__(self, name, type):
#         self.name = name
#         self.type = type
#         self.speed = 10

#     def breed(self):
#         print("Cho tôi ăn, cho tôi ăn!")

# class Dog(Animal):
#     def __init__(self, name, type, sound):
#         super().__init__(name, type)
#         self.sound = sound

#     # def breed(self):
#     #     return super().breed()
#     # Ghi đè phương thức - overwrite
#     def breed(self):
#         print("Gâu Gâu Gâu!")

# class Cat(Animal):
#     def __init__(self, name, type):
#         super().__init__(name, type)    

#     def breed(self):
#         print("Mèo méo meo mèo me!")

# dog_1 = Dog("Corgi", "Chó cảnh", "Ẳng ẳng")    
# # print(f"Đây là {dog_1.name} thuộc loại {dog_1.type} kêu {dog_1.sound}")
# print(dog_1.speed)
# # dog_1.breed()

# class A:
#     def show(self):
#         print("Đây là lớp A")

# class B(A):
#     def show(self):
#         return super().show()
    
# class C(A):
#     def show(self):
#         print("Đây là lớp C")

# class D(B, C):
#     # def show(self):
#     #     print("Đây là lớp D")
#     pass
# obj_d = D()
# print(D.mro())
# # obj_d.show()
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def transaction(self, amount):
        pass

    @abstractmethod
    def thank_you(self):
        pass

class PaymentMomo(Payment):
    def transaction(self, amount):
        print(f"Thanh toán momo với số tiền là {amount}")
    
    def thank_you(self):
        pass

class PaymentVNPay(Payment):
    def transaction(self, amount):
        print(f"Thanh toán VNpay với số tiền là {amount}")

    def thank_you(self):
        pass
        
momo = PaymentMomo()
momo.transaction(200000)
vnpay = PaymentVNPay()
vnpay.transaction(500000)