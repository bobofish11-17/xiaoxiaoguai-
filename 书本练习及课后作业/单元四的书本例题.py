 # 例题实训
a='不要打架'
test= (input("请输入一段话："))
for line in a:
    if line in test:
        test=test.replace(line,'*')
print(test)


a="他们说abc ..,,,  三个人都请假了 ！ 今晚的卫生没有同学打扫了  ！"
print(a)
print('1.删除空格')
print('2.英文标点的替换')
print('3.首字母大写')
print('4.退出')
while True:
    option = input("请输入功能选入；\n")
    if option=='1':
        a=a.replace(' ','')
        print(a)
    elif option=='2':
#         替换英文标点
        for i in a:
            if i==',':
                a=a.replace(',', ', ')
            elif i=='.':
                a=a.replace('.','。')
            elif i=='?':
                a=a.replace('?','？')
            elif i == '?':
                a=a.replace("‘","“")
        a=a
        print(a)
    elif option=='3':
        a=a.upper()
        print(a)
    elif option=='4':
         break

