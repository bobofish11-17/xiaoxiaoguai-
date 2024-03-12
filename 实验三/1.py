def m(weight,height):
    m=(weight)/pow(height,2)
    if 0<=m<=18.5:
        print('过轻')
    elif 18.5<m<=25:
        print('正常')
    elif 25<m<=28:
        print('过轻')
    elif 28<m<=32:
        print('肥胖')
    elif m>32:
        print('严重肥胖')
weight=float(input('请输入体重：'))
height=float(input('请输入身高：'))
m(weight,height)







