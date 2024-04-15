list_a=('p','y','t','h','o','n')
list_b=('de','fe',2.3,list_a)
print(list_b)


list_s=["Java","C#","Python","PHP"]
print(list_s[2])
print(list_s[1])

a=['p','y','t','h','o','n']
print(a[1:4:2])
print(a[2:])
print(a[::-1])
'''倒序输入'''

a=['p','y','t','h','o','n',',gthhh',',vnof']
for i in a:
    print(i,end='')

a=[1,2,3,4]
print(1 in a)
'''判断正误'''


a=[1,2,3,4,5]
a.append(999)
print(a)
'''append为添加'''

a=['a','b','c']
b=[1,2,3]
a.extend(b)
print(a)
'''将两个列表联合起立'''

names=['lisa','samu','tomy']
names.insert(2,'ndjihdui')
print(names)
'''insert  插入到指定位置'''

a=[1,9,3,6,8,5,4,75,66]
b=[6,9,8,5,6,5655]
c=['jishi','nxh','gxyusyxgsf']
a.sort()
'''将a从小到大排序'''
b.sort(reverse=True)
'''将b倒序排列'''
c.sort(key=len)
'''将c按照长度排列'''
print(a)
print(b)
print(c)


a=[1,5,6,3,2,9,8]
b=sorted(a)
print(a)
print(b)
'''sorted可以不对原列表产生影响'''


a=['e','t','g','j','d']
a.reverse()
print(a)
'''将列表的倒序'''

names=['nudsi','uidh','njdi']
del names[1]
print(names)
'''删除指定元素'''

a=['h','n','d','y','p']
a.remove('d')
print(a)
'''remove可以移除列表的元素，一次只能删除一个'''

a=[1,4,3,5,7,2,8]
print(a.pop())
'''将列表中的最后一个元素移出来'''
# print(a.pop(1))
'''将列表的序号第一个元素删除'''


a=[1,2,3,4,6,7,5]
a=[b*b for b in a]
print(a)
a=[b for b in a if b>4]
print(a)
'''若是在输出a的后面想继续用输出后的a，则例如第三个a的写法加上if，就可以继续用第二个a'''

t1=()
t2=(1,)
t3=('typhon')
t4=(1,'c',('e',2))
print(t2[0])
print(t3[2:4])
for data in t3:
    print(data)
'''（）创建空元祖，tuple 也可以创建空元祖，单个元祖必须用逗号隔开'''

s1=set([1,2,3])
s2=set((2,3,4))
s3=set('python')
s4=set(range(5))
s1.add('s')
s2.remove(3)
s3.discard('t')
print(s1)
print(s2)
print(s3)
data=s4.pop()
s3.clear()
print(s3)
print(s4)
s6=s2.copy()
s4.isdisjoint(s2)
print(s6)
print(s4)


a=[1,2,3,5,6,8,9,6,7,44,66]
s=[data for data in a if data%2==0]
print(s)

a={'name':'jack','age':'10','height':'55'}
print(a.items())
print(a.keys())
print(a.values())
'''keys 表示键名，values, 表示键值，items, 用整个元祖将a转换为列表'''


a={'name':'jack','age':'10','height':'55'}
for key in a.keys():
    print(key)
'''循环每一个键名'''

# a={'name':'jack','age':'10','height':'55'}
a['jinh']=76
print(a)
''' 列表的添加'''

a={'name':'jack','age':'10','height':'55'}
a.update(nis=89)
print(a)
'''update  功能类似于add'''


a={'name':'jack','age':'10','height':'55'}
print(a.pop('name'))
print(a)
'''删除时，只能写键名'''

a={'name':'jack','age':'10','height':'55'}
a.clear()
print(a)
'''清除列表所有内容'''

a={'name':'jack','age':'10','height':'55'}
b={value:key for key,value in a.items()}
print(b)
'''列表推导式,交换键名和键值'''


