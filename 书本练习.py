# print(10/2.0)
# print(10-(3+5j))
'''转为浮点数和复数'''


'''用海龟计算a的值'''
# a=1
# result=a+(b:=3)
# print(result)

#
# x='hujshudkcndjkc'
# y='hui'
# print(y in x)
# print(y not in x )
'''成员运算符，in 与 not in 的用法'''

# a=9
# print(bin(a<<4))
'''左移等于操作数乘2的n次方'''
# print(bin(a>>4))
'''右移等于操作数除2的n次方    n为移的位数'''



# a=9
# b=3
# print(bin(a&b))
'''按位与运算符'''
# print(bin(a|b))
'''按位或运算符'''



'''按位异或运算符'''
# a=8
# b=4
# print(bin(a^b))
#


# a=9
# print(bin(~a))
'''按位取反运算符'''


'''运算符优先级'''
# a=20
# b=2
# c=15
# n=(a-b)+c
# m=a/b%c    先执行在执除法再 取余
# p=c**b*a    先执行幂运算，在执行相乘运算
# print(n)
# print(m)
# print(p)


# 单元二
# score=90
# if score >=60:
#     print("考试及格！")
#
#
# score=90
# if score>=60:
#     print("考试及格")
# else:
#     print("不及格")
#
#
# score = 88
# if score>=85:
#     print('优秀')
# elif 75<=score<85:
#     print('良好')
# elif 60<=score<75:
#     print('中等')
# else:
#     print('差')
#
#
# year=2020
# month=2
# if month in [1,3,5,7,8,10,12]:
#     print("%d月有31天"% month)
# elif month in [4,6,9,11]:
#     print("%d月有30天"%month)
# elif month==2:
#     if year % 400==0 or year % 4==0 and year % 100 != 0 :
#         print("%d年%d月有29天" %(year,month))
#     else:
#         print('%d年%d月有29天' %(year,month))
#
#
# i=1
# result=0
# while i<=10:
#     result +=i
#     i+=1
# print(result)
#
#
# while True:
#     print("我是无限循环.....")
#
#
# for word in "python":
#     print(word)
#
#
#
# for i in range(5):
#     print(i)
#
# i=1
# while i<6:
#     j=0
#     while j<i:
#         print("*",end='')
#         j+=1
#     print()
#     i+=1
#
#
# for i in range(1,6):
#     for j in range(i):
#         print("*",end='')
#     print()
#



# 第二章实训
# T(k)=t(°C)+273.15
# celsius = float (input("请输入摄氏度:"))
# kelvin = celsius+237015
# print(celsius,"°对应的开尔文为：",kelvin)
#
#
#
# height = float(input("请输入您的身高："))
# weight = float(input("请输入您的体重（kg）:"))
# BMI=weight / (height*height)
# print('您的BMI的值为',BMI)
#

# # # 逢七拍手游戏
# for i in range(1,101):
#     if "7" in str(i) or int (i) % 7==0:
#         print('*',end='.')
#     elif "7" not in str(i) and int (i) %7 !=0:
#         print(i,end=',')
#
#
#
#
#
# # 打印五子棋期盼
# size=int(input("请输入企盼的大小："))
# for i in range(size):
#     for j in range(size):
#         if i==0 and j==0:
#             print("左上",end='')
#         elif i==0 and j==size-1:
#             print("右上",end='')
#         elif i==  size-1 and j==0:
#             print("左下",end='')
#         elif i==size-1 and j==size-1:
#             print("右下",end='')
#         elif j==0:
#             print("左",end='')
#         elif i==size-1:
#             print("下",end='')
#         elif j==size-1:
#             print('右',end='')
#         elif i==0:
#             print("内部",end='')
#     print('')



# 第四章
# print("let's learn python")
#
#
# value=10
# format = '我今年%d岁'
# print(format % value)
#
#
# # 永%格式化转换
# name='张倩'
# age=17
# address='北京市'
# print('--------------------------')
# print("姓名; %s" % name)
# print("年龄： %d\n家庭住址 ： %s" % (age,address))
# print('---------------------------')
#
#
#
# name='张倩'
# string="姓名:{}"
# print(string.format(name))
#
# name='张倩'
# age=12
# string="姓名:{}\n 年龄：{}"
# print(string.format(name,age))
#
#
#
# points=12
# total=22
# print('所占百分比：{:.2%}'.format(points/total))
#
#
#
# word='t'
# string='python'
# result=string.find(word)
# print(result)
#
#
#
# string='hiuoyhiokgiuh huiy hgu  are  is de ji'
# a=string.replace("are","iddfghuy")
# print(a)
#
# a='jikdioehhbijsljhosfgiiefghocd'
# print(a.split('i',2))
# print(a.split('osfg'))
# print(a.split('o',3))
# '''切片从哪里开始切，切几次'''
#
# start='hellow'
# end='jionbdf'
# # print(start+end)
#
# a='   i am a big pig         '
# b=a.strip()
# c=a.lstrip()
# m=a.rstrip()
# print(b)
# print(c)
# print(m)
# '''strip 删除头部和尾部的空格
# lstrip  删除字符串头部的空格
# rstrip 删除字符串尾部的空格'''
#
# a='dear lise AAIIk'
# upper=a.upper()
# lower=a.lower()
# cap=a.capitalize()
# title=a.title()
# print(upper)
# print(lower)
# print(cap)
# # print(title)
# ''' upper 将字符串中的字母全部转化为大写字母
# lower 将字符串中的字母全部转化为小写
# cap 将字符串中的首字母全部转化为大写
# title 每个单词的首字母变为大写字母'''
#
# a='djiidnfnn '
# b=a.center(20,'-')
# c=a.ljust(20,'*')
# m=a.rjust(20,'!')
# print(b)
# print(c)
# print(m)
# ''' center  的意思是居中对齐 缺的用 - 补齐
# ljust 左对齐，缺的用*补齐
# rjust 右对齐 缺的用感叹号补齐'''


# # 例题实训
# a='不要打架'
# test= (input("请输入一段话："))
# for line in a:
#     if line in test:
#         test=test.replace(line,'*')
# print(test)
#
#
# a="他们说abc ..,,,  三个人都请假了 ！ 今晚的卫生没有同学打扫了  ！"
# print(a)
# print('1.删除空格')
# print('2.英文标点的替换')
# print('3.首字母大写')
# print('4.退出')
# while True:
#     option = input("请输入功能选入；\n")
#     if option=='1':
#         a=a.replace(' ','')
#         print(a)
#     elif option=='2':
# #         替换英文标点
#         for i in a:
#             if i==',':
#                 a=a.replace(',', ', ')
#             elif i=='.':
#                 a=a.replace('.','。')
#             elif i=='?':
#                 a=a.replace('?','？')
#             elif i == '?':
#                 a=a.replace("‘","“")
#         a=a
#         print(a)
#     elif option=='3':
#         a=a.upper()
#         print(a)
#     elif option=='4':
#          break
#



# 第五章
# list_a=('p','y','t','h','o','n')
# list_b=('de','fe',2.3,list_a)
# print(list_b)
#
#
# list_s=["Java","C#","Python","PHP"]
# print(list_s[2])
# print(list_s[1])
#
# a=['p','y','t','h','o','n']
# print(a[1:4:2])
# print(a[2:])
# print(a[::-1])
# '''倒序输入'''
#
# a=['p','y','t','h','o','n',',gthhh',',vnof']
# for i in a:
#     print(i,end='')
#
# a=[1,2,3,4]
# print(1 in a)
# '''判断正误'''
#
#
# a=[1,2,3,4,5]
# a.append(999)
# print(a)
# '''append为添加'''
#
# a=['a','b','c']
# b=[1,2,3]
# a.extend(b)
# print(a)
# '''将两个列表联合起立'''
#
# names=['lisa','samu','tomy']
# names.insert(2,'ndjihdui')
# print(names)
# '''insert  插入到指定位置'''
#
# a=[1,9,3,6,8,5,4,75,66]
# b=[6,9,8,5,6,5655]
# c=['jishi','nxh','gxyusyxgsf']
# a.sort()
# '''将a从小到大排序'''
# b.sort(reverse=True)
# '''将b倒序排列'''
# c.sort(key=len)
# '''将c按照长度排列'''
# print(a)
# print(b)
# print(c)
#
#
# a=[1,5,6,3,2,9,8]
# b=sorted(a)
# print(a)
# print(b)
# '''sorted可以不对原列表产生影响'''
#
#
# a=['e','t','g','j','d']
# a.reverse()
# print(a)
# '''将列表的倒序'''
#
# names=['nudsi','uidh','njdi']
# del names[1]
# print(names)
# '''删除指定元素'''
#
# a=['h','n','d','y','p']
# a.remove('d')
# print(a)
# '''remove可以移除列表的元素，一次只能删除一个'''
#
# a=[1,4,3,5,7,2,8]
# print(a.pop())
# '''将列表中的最后一个元素移出来'''
# # print(a.pop(1))
# '''将列表的序号第一个元素删除'''
#
#
# a=[1,2,3,4,6,7,5]
# a=[b*b for b in a]
# print(a)
# a=[b for b in a if b>4]
# print(a)
# '''若是在输出a的后面想继续用输出后的a，则例如第三个a的写法加上if，就可以继续用第二个a'''
#
# t1=()
# t2=(1,)
# t3=('typhon')
# t4=(1,'c',('e',2))
# print(t2[0])
# print(t3[2:4])
# for data in t3:
#     print(data)
# '''（）创建空元祖，tuple 也可以创建空元祖，单个元祖必须用逗号隔开'''
#
# s1=set([1,2,3])
# s2=set((2,3,4))
# s3=set('python')
# s4=set(range(5))
# s1.add('s')
# s2.remove(3)
# s3.discard('t')
# print(s1)
# print(s2)
# print(s3)
# data=s4.pop()
# s3.clear()
# print(s3)
# print(s4)
# s6=s2.copy()
# s4.isdisjoint(s2)
# print(s6)
# print(s4)
#
#
# a=[1,2,3,5,6,8,9,6,7,44,66]
# s=[data for data in a if data%2==0]
# print(s)
#
# a={'name':'jack','age':'10','height':'55'}
# print(a.items())
# print(a.keys())
# print(a.values())
# '''keys 表示键名，values, 表示键值，items, 用整个元祖将a转换为列表'''
#
#
# a={'name':'jack','age':'10','height':'55'}
# for key in a.keys():
#     print(key)
# '''循环每一个键名'''
#
# # a={'name':'jack','age':'10','height':'55'}
# a['jinh']=76
# print(a)
# ''' 列表的添加'''
#
# a={'name':'jack','age':'10','height':'55'}
# a.update(nis=89)
# print(a)
# '''update  功能类似于add'''
#
#
# a={'name':'jack','age':'10','height':'55'}
# print(a.pop('name'))
# print(a)
# '''删除时，只能写键名'''
#
# a={'name':'jack','age':'10','height':'55'}
# a.clear()
# print(a)
# '''清除列表所有内容'''
#
# a={'name':'jack','age':'10','height':'55'}
# b={value:key for key,value in a.items()}
# print(b)
# '''列表推导式,交换键名和键值'''
#


# 第五单元课后习题
# score_li=[]
# score_total=0
# for i in range(1,11):
#     score=float(input(f'请输入{i}位选手的成绩'))
#     score_li.append(score)
# score_li.sort()
# print(f'去掉一个最低分：{score_li [0]}')
# print(f"去掉一个最高分：{score_li[len(score_li )-1]}")
# score_li.remove(score_li[0])
# score_li.pop()
# for j in score_li:
#     score_total+=j
# print(f'选手最高分：{score_total/(len(score_li))}')
# '''根据选手得分 去掉最高分和最低分，最后算出选手得分'''
#
#
#
# n=5
# magic_square=[[0 for x in range(n)] for y in range(n)]
# i=n/2
# j=n-1
# num=1
# while num <=(n*n):
#     if i==-1 and j==n:
#         j=n-2
#         i=0
#     else:
#         if j==n:
#             j=0
#         if i<0:
#             i=n-1
#     if magic_square[int(i)][int(j)]:
#             j=j-2
#             i=i+1
#             continue
#     else:
#             magic_square[int(i)][int(j)]=num
#             num=num+1
#     j=j+1
#     i=i-1
# for i in range(0,n):
#     for j in range(0,n):
#         print('%2d'%(magic_square[i][j]),end=' ')
#         if j==n-1:
#             print()
# '''列出一个方阵5*5的，然后方阵中的每个元素都不相等
# 2.每行每列以及主副对角线上的元素之和都相等'''
#
#
#
# '''接受选手的名字和票数，票数越多排名越靠前'''
#
# player_info={}
# li=[]
# print('请输入quit 表示选手成绩录入完毕')
# while True:
#     name=input("请表示 选手的名称：\n")
#     if name=='quit':
#         break
#     score=float(input("请输入选手票数"))
#     player_info[name]=score
# items=player_info.items()
# for j in items:
#     li.append([j[1],j[0]])
# li.sort()
# count=len(li)-1
# for i in range(1,len(li)+1):
#     print(f"第{i}名：{li [count][1]},成绩为{li[count][0]}分")
#     count-=1
#
# '''输出quit时，代码结束，并且做出相应排序'''
#
#
#
# '''通讯录里记录了联系人姓名联系方式的名录，可实现通讯录的添加，查看，删除，修改以及查找联系人的功能'''
#
# person_info=[]
# print("=" * 20)
# print('欢迎使用通讯录：')
# print("1.添加联系人")
# print("2.查看通讯录")
# print("3.删除联系人")
# print("4.修改联系人信息")
# print("5.查找联系人")
# print("6.退出")
# print("=" * 20)
# while True:
#     per_dict={}
#     fun_num=input('请输入功能序号：')
#     if fun_num=='1':
#         per_name=input("请输入联系人的姓名：")
#         phone_num= input("请输入联系人的手机号：")
#         per_email=input('请输入联系人的邮箱：')
#         per_address=input("请输入联系的地址：")
# #         判断输入是否为空
#         if per_name.strip() == '':
#             print('请输入正确的信息')
#             continue
#         else:
#             per_dict.update({'姓名':per_name==' ',
#                              '手机号':phone_num,
#                              '电子邮件':per_email,
#                              '联系地址':per_address})
#             person_info.append(per_dict)
#             print('保存成功')
#     elif fun_num=='2':
#         if len(person_info ) == 0:
#             print('通讯录无信息')
#         for i in person_info:
#             for title,info in i.items():
#                 print(title+ ':' +str(info))
#     elif fun_num=='3':
#         if len(person_info)!=0:
#             del_name= input('请输入要删除的联系人姓名：')
#             for i in person_info:
#                 if del_name in i.values():
#                     person_info.remove(i)
#                     print(person_info)
#                     print('删除成功')
#                 else:
#                     print('该联系人不在通讯录里')
#         else:
#             print('通讯录里无信息')
#     elif fun_num =='4':
#         if len(person_info)!=0:
#             modi_info=input("请输入要修改的联系人：")
#             for i in person_info:
#                 if modi_info in i.values():
#                     index_num=person_info.index(i)
#                     dict_cur_perinfo=person_info[index_num]
#                     for title,info in dict_cur_perinfo.items():
#                         print(title+':'+info)
#                     modi_name=input("请输入新的姓名：")
#                     moid_phone=input("请输入新的手机号")
#                     moid_email=input("请输入新的邮箱")
#                     moid_address=input("请输入新的地址")
#                     dict_cur_perinfo.updata(姓名=modi_name)
#                     dict_cur_perinfo.update(手机号=moid_phone)
#                     dict_cur_perinfo.update(电子邮箱=moid_email)
#                     dict_cur_perinfo.update(联系地址=moid_address)
#                     print(person_info)
#             else:
#                 print('通讯录里无信息')
#         elif fun_num == '5':
#             if len(person_info)!=0:
#                 query_name=input("请输入要查找的联系人的姓名;")
#                 for i in person_info:
#                     if query_name in i.values():
#                         index_num=person_info.index(i)
#                         for title, info in person_info[index_num].items():
#                             print ((title+ ':' +info))
#                         break
#                     else:
#                         print('该联系人不在通讯录里')
#                 else:
#                     print('通讯录无信息')
#             elif fun_num =='6':
#                 break
#
#
# def add(a,b):
#     c=a+b
#     print(c)
# add(22,66)
'''函数的调用，加法'''

# def add(a,b):
#     c=a+b
#     print(c)
#     def test():
#         print("我是内层函数")
#     test()
# add(22,66)
'''函数的嵌套'''








































































