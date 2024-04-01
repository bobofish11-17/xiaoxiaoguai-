count=0
def move(n,a,b,c):
    global count
    if n==1:
        print("将{}个盘子：{}->{}".format(n,a,b))
        count+=1
    else:
        move(n-1,a,c,b)
        print("将{}号盘子：{}->{}".format(n,a,b))
        count+=1
        move(n-1,c,b,a)
move(3,'A','B','C')
print("一共需要",count,"步")