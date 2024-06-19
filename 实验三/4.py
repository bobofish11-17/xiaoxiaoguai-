
for i in range(100,1000):
    a=i%10
    b=i%100//10
    c=i//100
    if a**3+b**3+c**3==i:
        print(i)

# for L in range(100,1000):
#     e=L%10
#     r=L%100//10
#     w=L//100
#     if L==(e**3+r**3+w**3):
#         print('L='+str(L))
