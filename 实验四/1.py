s=input("请输入一串字符串")
n1,n2,n3,other=0,0,0,0
for i in s:
    if ord('a')<=ord(i)<=ord('z') or ord('A')<=ord(i)<=ord('Z'):
        n1+=1
    elif '0'<=i<='9':
        n2+=1
    elif i.isspace():
        n3+=1
    else:
        other+=1
print("字母有{}个，数字有{}个，空格有{}个，其他字符有{}个".format(n1,n2,n3,other))
