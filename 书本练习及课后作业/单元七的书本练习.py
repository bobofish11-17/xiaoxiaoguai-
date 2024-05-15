# open("D:\python文件\西游记.txt",'r',encoding='utf-8')
'''encording 用于指定文件的编码格式 ，常见的编码格式有 “utf-8”  “ascii”'''

# -*- coding: utf-8 -*-
'''可在文档开头加入，防止格式错误'''

'''  r,只读不写   w,只写    a，追加   r+/rb+ 读或写的方式打开文本文件'''

# with open('文件') as f:
#     pass
'''f为接收打开的文件对象'''

# read(n=-1)
''' n为读取指定字节节数，若未提供或设置为-1，则一次读取并返回文件所有数据 '''
# with open('wnjain',mode='r')as f:
#     print(f.read(2))
    # print(f.read())
'''   假设文件内容为
    the a bindji ncudi 
      jdi ncuid jcid mjido                       
     则输出方式为
    th
    e bindji ncudi
    jdi ncuid jcid mjido'''

# with open("D:\python文件\西游记.txt",'r',encoding='utf-8') as f:
#     print(f.readline())
#     print(f.readline())
'''此代码为按行读取，（readline）'''
''' 而readlines则是读取所有的数据'''

# with open("D:\python文件\西游记.txt",'r',encoding='utf-8') as f:
#     print(f.readlines())
#     print(f.readlines())

# string="herjk jis miocd jocdl"
# with open('write_file.txt',mode='w',encoding='utf-8') as f:
#     size=f.write(string)
#     print(size)
'''数出了字符串的长度'''


# string="herjk jis；\ miocd jocdl\,"
# with open('write_file.txt',mode='w',encoding='utf-8') as f:
#     f.writelines(string)
'''没有输出内容，证明被写入文件'''

# with open('wenjain')as f:
#     f.tell()
#     loc=f.seek(5,0)
#     print(loc)
'''seek,的作用seek()只允许相对于文件首部移动文件读写位置
0 是表示文件开头，1 表示是使用当前读取位置  2 表示文件末尾'''














