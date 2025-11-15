import numpy as np
# shape() shape is an attribute (not a function) of NumPy arrays that tells you the dimensions
# (rows and columns) of the array
array_2d=np.array([[1,2,3],
                   [4,5,6]])
print(array_2d.shape)
# array.size---
# the return total element of array
arr_3d=np.array([[1,2,3],[4,5,6],[12,34,1]])
print(arr_3d.size)
print(arr_3d.shape)


### array.name=ndim
#     return the number of dimension
ar_1d=np.array([1,2,34,2])
ar_2d=np.array([[1,2,3],[4,5,6],[7,8,9]])
ar_3d=np.array([[[1,2,3,],[12,34,12,],[11,22,33]]])
print(ar_2d.ndim,ar_2d.ndim,ar_3d.ndim)

#dtype
   # data type the return
arr =np.array([10,20,30.5,40])
print(arr.dtype)



### astype
## new_array=array_name.astype.(new_datatype)
  # changes a datatpyes
arr=np.array([1.2,2.5,3.8])
print(arr.dtype)
int_array=arr.astype(int)
print(int_array)


print(arr**2)