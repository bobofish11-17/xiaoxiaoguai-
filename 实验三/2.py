sale=float(input('请输入销售额'))
if sale<=3000:
    s=2000
elif 3000<sale<=7000:
    s=2000+sale*0.1
elif 7000<sale<=10000:
    s=2000+sale*0.15
elif sale>10000:
    s=2000+sale*0.2
print("员工的薪水：{:.2f}".format(s))

