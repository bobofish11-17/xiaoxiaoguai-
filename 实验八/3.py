import numpy as np
array=np.linspace(1,10,20)
matrix=array.reshape(2,10)
print("转换后的矩阵g;",matrix)
row_sums=np.sum(matrix,axis=1)
print("每行元素的和是：",row_sums)