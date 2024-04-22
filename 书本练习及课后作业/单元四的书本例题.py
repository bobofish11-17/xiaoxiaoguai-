import time
incomplete_sign=50
print('='*23+'开始下载'+'='*25)
for i in range(incomplete_sign+1):
    completed="*"*i
    incomplete="."*(incomplete_sign-i)
    percenttage=(i/incomplete_sign)*100
    print("\r(:0f)%[{}{}]".format(percenttage,completed,incomplete,end=""))
    time.sleep(0.5)
print("\n"+'='*23+'下载完成'+'='*25)


#字符串的查找与替换
word='t'#规定要寻找的字母
string='Python'#字母所在列
result=string.find(word)#找字母
print(result)


#字符串的替换
string="All thing Are difficult before they Are easy. "
new_string=string.replace("Are","are")#不指定交换次数
print(new_string)

#指定交换次数
string='He said ,"you have to go forword ,Then turn left,'\
        'Then go forword ,and Then turn right."'
new_string=string.replace("Then","then",2)#2就是指定交换的次数
print(new_string)


#字符串的分割
string_example="The more effort you make,the more fortune you get. "
print(string_example.split())#以空格作为分隔符
print(string_example.split('m'))#以字母作为分隔符
print(string_example.split('e',2))#以字母作为分隔符，分割两次


#字符串的拼接
symbol='*'
world='Python'
print(symbol.join(world))


#加号连接符
start='Py'
end='thon'
print(start + end)


old_string='  Life is short,Use Python! '
strip_str=old_string.strip()
lstrip_str=old_string.lstrip()
rstrip_str=old_string.rstrip()
print(f'strip方法：{strip_str}')
print(f'lstirp方法：{lstrip_str}')
print(f'rstrip方法：{rstrip_str}')

old_string='  Life is short,Use Python! '
strip_str=old_string.strip()
lstrip_str=old_string.lstrip()
rstrip_str=old_string.rstrip()
print(f'strip方法：{strip_str}')
print(f'lstirp方法：{lstrip_str}')
print(f'rstrip方法：{rstrip_str}')


sentence='Hello world!'
center_str=sentence.center(13,'-')#长度为13，居中显示，用-补齐
ljust_str=sentence.ljust(13,'+')#长度为13，左对齐显示，用+补齐
rjust_str=sentence.rjust(13,'#')#长度为13，右对齐显示，用#补齐
print(f"居中显示:{center_str}")
print(f"左对齐显示:{ljust_str}")
print(f"右对齐显示:{rjust_str}")


#不太对
# string="敏感倾向、暴力倾向、不健康色彩、不文明词语。"
# new_string=string.replace("敏感倾向、暴力倾向、不健康色彩、不文明词语。","****、****、****、****。")#全部替换
# print(new_string)


#正确代码
senstive_character='你好'#敏感词库
test_senstive=input('请输入一段话：')#遍历输入字符是存在敏感词库中
for line in senstive_character:
    if line in test_senstive:#判断条件
        test_senstive=test_senstive.replace(line,'*')#符合上述判断条件，可以替换
print(test_senstive)

string="他问，你知道cab是什么单词的缩写吗？"
print('1.删除空格')#设置选项
print('2.英文标点替换')
print('3.首字母大写')
print('4.退出')
while True:#while循环
    option=input("请输入功能选项：\n")#选择输入功能项
    if option=='1':#判断条件：选择1时
        string=string.replace(' ','')#选择1替换的是空格
        print(string)
    elif option=='2':#判断条件为2是
        for i in string:#for循环里替换英文和中文
            if i ==',':
                string=string.replace(',','，')
            elif i =='.':
                string=string.replace('。','.')
            elif i =='?':
                string=string.replace('?','？')
            elif i  =='?':
                string=string.replace("'","‘")
        string=string
        print(string)
    elif option=='3':#选择3
        string=string.upper()#大写
        print(string)
    elif option=='4':#选择4
        break#退出程序


