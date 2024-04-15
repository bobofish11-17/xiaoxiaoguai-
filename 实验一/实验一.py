# n=int(input("请输入一个整数"))
# sum=0
# for i in range(n+1):
#     sum+=i
# print('1-%d的请求和结果是%d' %(n,sum))


# l=[]
# for i in range (3):
#     x=int(input("请输入整个这个数："))
#     l.append(x)
# l.sort()
# print(l)

# for i in range (1,10):
#     for j in range(1,i+1):
#         print("{}*{}={}".format(i,j,i*j),end='\t')
#     print('')
#
# l=[1,2]
# n=int(input(("斐波那契数列的长度:")))
# while(len(l)<n):
#     l.append(l[len(l)-1]+l[len(l)-2])
# print(l)

print("请输入所有的完数:")
for i in range(1,1001):
    sum=0
    for j in range(1,i):
        if(i%j==0):
            sum+=j
    if(sum==i):
        print(i)

