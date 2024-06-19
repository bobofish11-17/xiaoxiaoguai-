# def add(a,b):
#     result=a+b
#     print(result)
# add(11,11)
# print()
'''函数做加法'''

# def add(a,b):
#     result=a+b
#     print(result)
# def add_m(m,n):
#     result=m+n
#     print(result)
# add(11,22)
# add_m(66,2)
'''两个数相加，函数的嵌套 '''

# def add(a,b):
#     result=a+b
#     print(a+b)
#     def test():
#         print('我是内层函数')
#     test()
# add(10,50)
'''函数的叠加'''


# def max(a,b):
#     if a>b:
#         print(a,'是较大的值')
#     if b>a:
#         print(b,'是比较大的数')
# max(9,10)
'''两数比大小'''

# def connect(ip,port):
#     print(f'设备{ip}:{port}连接')
# connect(ip='2020.15.13.14',port=8082)
'''连接两个变量'''

# def func(a,b,/,c):
#     print(a,b,c)
# func(10,20,30)
# func(100,38,c=90)
'''/可以限定部分形参，赋值的时候也只能按照上面两种方式赋值'''

# def connect(ip,port=8080):
#     print(f'设备{ip}:{port}连接')
# connect(ip='2589030845')
# connect(ip='2020.36.58.47',port=8596)


# def test(**kwarge):
#     print(kwarge)
# test(a=88,b=66,c=99,d=5,m=6)
'''**对字典打包，*对元祖打包'''

# def test(a,b,c,d,e):
#     print(a,b,c,d,e)
#     nums=(11,22,33,44,55)
#     test(*nums)
'''元组被解包成多个值'''
'''打包和解包只能针对字典和元组'''


# def test(a,b,c=33,*arge,**kwargs):
#     print(a,b,*arge,**kwargs)
# test(1,2,3)
# test(1,5)
# test(1,3,6,48)
'''混合传递'''


# def a(words):
#     if '山寨' in words:
#         new_word=words.replace('山寨','**')
#         return new_word
# result=a('这个手机是山寨版')
# print(result)
'''函数的作用是替换'''

# def move(x,y,step):
#     nx=x+step
#     ny=y-step
#     return nx,ny
# result=move(100,100,60)
# print(result)
'''使角色返回到指定的位置'''

# number=10
# def one():
#     print(number)
# one()
# print(number)
'''第一个print 内部变量
第二个print 为外部变量  ,并且在函数内部只能访问全局变量而不能修改 全局变量'''
'''例如，在上述代码中，number作为一个全局变量，不能再第一个print下进行各种其他
例如加减，赋值等操作'''



# number=10
# def test_one():
#     global number
#     number+=1
#     print(number)
# test_one()
# print(number)

'''如果global介入，则可以改变'''
# def test():
#     number=10
#     def test_in():
#         nonlocal number
#         number=20
#     test_in()
#     print(number)
# test()
'''局部变量'''

# def func(num):
#     if num==1:
#         return 1
#     else:
#         return num*func(num-1)
# num=int(input('请输入一个整数'))
# result=func(num)
# print(f'{num}!=%d' %result)
'''求阶乘'''























































