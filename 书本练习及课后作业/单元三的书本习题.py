# # 逢七拍手游戏
for i in range(1,101):
    if "7" in str(i) or int (i) % 7==0:
        print('*',end='.')
    elif "7" not in str(i) and int (i) %7 !=0:
        print(i,end=',')





# 打印五子棋期盼
size=int(input("请输入企盼的大小："))
for i in range(size):
    for j in range(size):
        if i==0 and j==0:
            print("左上",end='')
        elif i==0 and j==size-1:
            print("右上",end='')
        elif i==  size-1 and j==0:
            print("左下",end='')
        elif i==size-1 and j==size-1:
            print("右下",end='')
        elif j==0:
            print("左",end='')
        elif i==size-1:
            print("下",end='')
        elif j==size-1:
            print('右',end='')
        elif i==0:
            print("内部",end='')
    print('')
