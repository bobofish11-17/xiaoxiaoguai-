
# 角谷猜想
def guess(number):
    i=0
    original_number=number
    while number!=1:
        if number %2 ==0:
            number=number/2
        else:
            number = number*3+1
        i+=1
    print(f"{original_number}经过了{i}次变换后变为1")
num=int(input("请输入一个大于1的正整数："))
guess(num)
'''输入一个数，经过多次变换变为1'''

# 自动贩售机
def all_goods():
    goods={"coco":2.5,"chabaidao":5.6,"冰红茶":56,"酸辣粉":58,"绿茶":63}
    return goods
def show_goods():
    for x,y in all_goods().items():
        print(x,":",str(y)+"元")
def total(goods_dict):
    count=0
    for name , num in goods_dict.items():
        total_money=all_goods()[name]*num
        count+=total_money
    print("需要支付的金额：",count,"元")
def main():
    goods_dict=()
    print("饮品自动贩售机")
    show_goods()
    print("输入q完成购买")
    while True:
        goods_name=input("请输入购物的商品：")
        if goods_name=='q':
            break
        if goods_name in[g_name for g_name in all_goods().keys()]:
            goods_num=input("请输入购物数量：")
            if goods_num.isdigit():
                goods_dict[goods_name]=float(goods_num)
                print("商品的数量不合法")
        else:
            print("请输入正确的商品名称")
    total(goods_dict)
if __name__ == '__main__':
    main()


'''归并排序'''
def fibonacct(month):
    if month==0 or month==1:
        return 1
    else:
        return fibonacct(month-1)+fibonacct(month-2)
result=fibonacct(12)
print(result)

def merge_sort(li):
    n=len(li)
    if n==1:
        return li
    mid=n//2
    left=li[:mid]
    right=li[mid:]
    left_res=merge_sort(left)
    right_res=merge_sort(right)
    result=merge(left_res,right_res)
    return result
def merge(left,right):
    result=[]
    left_index=0
    right_index=0
    while left_index<len(left)and right_index<len(right):
        if left[left_index]<=right[right_index]:
            result.append(left[left_index])
            left_index+=1
        else:
            result.append(right[right_index])
            right_index+=1
    result+=right[right_index:]
    result+=left[left_index:]
    return result
if __name__=='__main__':
    list_demo=[6,5,7,4,3,1]
    print(merge_sort(list_demo))


# 学生统计信息
student_infos=[]
def print_menu():
    print('='*30)
    print('学生管理系统V1.0')
    print('1.添加学生管理信息')
    print('2.删除学生信息')
    print('3.修改学生信息')
    print('4.显示学生所有信息')
    print('5.保存数据')
    print('0.退出系统')
def add_info():
    new_name=input('请输入新学生的名字')
    new_sex=input('请输入新生的性别')
    new_phone=input('请输入新生的手机号码')
    new_infos={}
    new_infos['name']=new_name
    new_infos['sex']=new_sex
    new_infos['phone']=new_phone
    student_infos.append(new_infos)

'''删除一个学生的信息'''
def del_info(student):
    del_number=int(input('请输入要删除的序号'))-1
    del student[del_number]

'''修改一个学生的信息'''
def modify_info():
    student_id=int(input('请输入要修改学生的序号'))
    new_name=input('请输入新生的名字：')
    new_sex=input('请输入性别：')
    new_phone=input('请输入新生的手机号码')
    student_infos[student_id-1]['name']=new_name
    student_infos[student_id-1]['sex']=new_sex
    student_infos[student_id-1]['phone']=new_phone
def show_infos():
    print('='*30)
    print('学生的信息如下')
    print('='*30)
    print('序号,  姓名， 性别， 手机号码' )
    i=1
    for temp in student_infos:
        print("%d    %s    %s    %s" %(i,temp['name'],temp['sex'],temp['phone']))
        i+=1
'''保存当前所有的学生信息到文件中'''
def save_to_file():
    pass
def recover_data():
    global student_infos
    file=open("D:/python文件/backup.data.docx")
    content=file.read()
    if content !=" ":
        student_infos=eval(content)
    file.close()

def main():
    recover_data()
    while True:
        print_menu()
        key=input("请输入对应功能的数字：")
        if key=='1':
            add_info()
        elif key=='2':
            del_info(student_infos)
        elif key=='3':
            modify_info()
        elif key=='4':
            show_infos()
        elif key=='5':
            save_to_file()
        elif key=='0':
            quit_confirm=input('亲，您真的要退出吗？')
            if quit_confirm=='Yes':
                break
            else:
                print('输入有误，请重新输入')
main()





















