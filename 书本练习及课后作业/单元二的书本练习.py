##if True:
#     print("Answer")
#     print("True")
# else:
#     print("Answer")
# print("False")

# decimal = 10        十进制数
# bin_num = 0b1010        二进制数
# print(bin(decimal))    将十进制转化为二进制
# print(oct(decimal))     将十进制转为八进制
# print(int(bin_num))     将二进制0b1010转化为十进制
# print(hex(decimal))        将十进制转化为十六进制


# complex_one = 1+2j
# print(complex_one.real)       求复数的实部
# print(complex_one.imag)       获取复数的虚部


# 布尔类型

# print(bool(0))
# print(bool(''))
# print(bool(1))
'''布尔类型(bool)是一种特殊的整型，其值True 对应整数1，False 对应整数0。Pvthon
中常见的布尔值为False 的数据如下:
(1)None;
(2)False;
(3)任何数字类型的0，如0、0.0、0j;
(4)任何空序列，如"、0、0];
(5)空字典，如0。
'''


'数据类型转换'
# a=7
# b=3.3
# print(int(b))
# print(float(a))
# print(complex(b))


# a=9
# print(bin(a<<4))
# print(bin(a>>4))
"""箭头向左为9乘以二得四次方
向右为9除以二的四次方"""


# a=3           '^  的名称为按位异或与'
# b=2
# print(bin(a^b))
'''布尔类型(bool)是一种特殊的整型，其值True 对应整数1，False 对应整数0。Pvthon 
中常见的布尔值为False 的数据如下: 
(1)None; 
(2)False; 
(3)任何数字类型的0，如0、0.0、0j; 
(4)任何空序列，如"、0、0]; 
(5)空字典，如0。
'''

# print(10/2.0)
# print(10-(3+5j))
'''转为浮点数和复数'''


'''用海龟计算a的值'''
# a=1
# result=a+(b:=3)
# print(result)

#
x='hujshudkcndjkc'
y='hui'
print(y in x)
print(y not in x )
'''成员运算符，in 与 not in 的用法'''

a=9
print(bin(a<<4))
'''左移等于操作数乘2的n次方'''
print(bin(a>>4))
'''右移等于操作数除2的n次方    n为移的位数'''



a=9
b=3
print(bin(a&b))
'''按位与运算符'''
print(bin(a|b))
'''按位或运算符'''



'''按位异或运算符'''
a=8
b=4
print(bin(a^b))



a=9
print(bin(~a))
'''按位取反运算符'''


'''运算符优先级'''
a=20
b=2
c=15
n=(a-b)+c
m=a/b%c
# 先执行在执除法再 取余
p=c**b*a
# 先执行幂运算，在执行相乘运算
print(n)
print(m)
print(p)
