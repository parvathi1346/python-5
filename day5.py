# # contains duplicate
# def containsDuplicate(nums):
#     return len(nums) != len(set(nums))
# if __name__ == "__main__":
#     nums = [1, 2, 3, 4, 1]
#     if containsDuplicate(nums):
#         print("True - Contains duplicate")
#     else:
#         print("False - All elements are distinct")



# combination
# def combine(n, k):
#     result = []
#     def backtrack(start, path):
#         if len(path) == k:
#             result.append(path[:])
#             return
#         for i in range(start, n + 1):
#             path.append(i)
#             backtrack(i + 1, path)
#             path.pop()
#     backtrack(1, [])
#     return result
# if __name__ == "__main__":
#     n = 4
#     k = 2
#     combinations = combine(n, k)
#     print(combinations)


# # power of four
# n = int(input())
# if n > 0 and n & (n - 1) == 0 and n % 3 == 1:
#     print("True")
# else:
#     print("False")



# # power of two
# n = int(input())
# if n > 0 and n & (n - 1) == 0:
#     print("True")
# else:
#     print("False")



# power of three
# n = int(input())
# while n > 0 and n % 3 == 0:
#     n //= 3
# print(n == 1)



# best time to buy and sell stack
# prices = list(map(int, input().split()))
# min_price = float('inf')
# max_profit = 0
# for price in prices:
#     min_price = min(min_price, price)
#     max_profit = max(max_profit, price - min_price)
# print(max_profit)



# oops


# class student:
#     def details(self,name,marks):
        
#         if marks>=40:
#             result="pass"
#             print(result)
#             print(name,marks)
#         else:
#             print("fail")
# b1=student()
# b2=student()
# b1.details("rvs",98)



#syntax
# class ClassName:  
#     def method_name(self):   
#         print("message")
# obj = ClassName()
# obj.method_name()   


# class student:
# class Student:
#     def __init__(self, name, marks): 
#         self.name = name
#         self.marks = marks
#     def show_results(self):
#         if self.marks >= 40:
#             result = "pass"
#         else:
#             result = "fail"
#         print("\nStudent name:", self.name)
#         print("Marks:", self.marks)
#         print("Result:", result)
# name = input("Enter name: ")
# marks = int(input("Enter marks: "))
# b1 = Student(name, marks)
# b1.show_results()


class TemperatureConverter:
     def __init__(self, celsius_list):
        self.celsius_list = celsius_list
        self.fahrenheit_list = []  
     def convert_to_fahrenheit(self):
        for temp in self.celsius_list:
            b = (9/5) * temp + 32
            self.fahrenheit_list.append(b)
        return self.fahrenheit_list
converter = TemperatureConverter([10, 20, 30, 40, 50])
fahrenheit = converter.convert_to_fahrenheit()
print(fahrenheit)

