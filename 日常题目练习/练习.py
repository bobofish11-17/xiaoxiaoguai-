# def find_max_using_stack(numbers):
#     stack=[]
#     for num in numbers:
#         stack.append(num)
#     max_value=float('-inf')
#     while stack:
#         current = stack.pop()
#         if current >max_value:
#             max_value=current
#     return max_value
# input_numbers=input("输入一串数字列表:")
# numbers=list(map(int,input_numbers.split(' ')))
# max_value=(find_max_using_stack(numbers))
# print(f'最大值是:{max_value}')
'''用栈找出一串用空格分开数字中最大值'''


# def twonum(num,tar):
#     for i in num:
#         i+=1
#         for j in num:
#             if tar-j==i:
#                 res=num.index(j),num.index(i)
#                 return list(res)
# num=[5,3,6,2,5,3]
# tar=8
# for i in num:
#     i += 1
#     for j in num:
#         if tar - j == i:
#             res = num.index(j), num.index(i)
#             print(res)
'''找出相应下标对应的数，局限性较大'''


# class Solution(object):
#     def __init__(self):
#         self.temp=0
#     def zuichangzifuchuan(self,s):
#         for i in range(len(s)):
#             for j in range(len(s)):
#                 if len(s[i:j])<=len(set(s)):
#                     n=s[i:j]
#                     for i in range(len(n)):
#                         for j in range(i+1,len(n)):
#                             if n[i]==n[j]:
#                                 break
#                             else:
#                                 m=len(n)
#                                 if m>self.temp:
#                                     self.temp=m
#         return self.temp
# s=input("s=")
# tt=Solution()
# print(tt.zuichangzifuchuan(s))
'''输入一串字符，数出不相同的字母'''
'''set()得到一个无序且不重复的元素集合
s[i:j]  s 中的i个元素到第j个元素'''




























































