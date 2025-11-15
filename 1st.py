import numpy as np

python_list = [1, 2, 3, 45, 12]
print(python_list)

numpy_array = np.array([1.2, 2.5, 3.8])
int_arr=numpy_array.astype(int)
print(numpy_array)
print(int_arr)
print(int_arr.dtype)
print(int_arr)

# wth default value add the zeros(shape)
zeroes_array=np.zeros(4)
print(zeroes_array)

#####ones(shape)
ones_array=np.ones((2,3))
print(ones_array)


### full(shape,value)
#                    the used fro spafic value add the are used

filled_array=np.full((3,3),10)
print(filled_array)

# createing sequences  of number in numpy

### arange()
##arange(start,stop,step_values)
arr=np.arange(1,10,2)
print(arr)


### creating identity matrices

# linspace() the create inbuilt method which used to create the equally spaced values between the give limits
# by defualt it will grerate 50 number
x=np.linspace(1,10,5)

# randint():
#      this function is used to generate random integer number between the give limit
ran=np.random.randint(1,5,2)




### rand :-
# This function is used to generate a random number
# between 0 to 1.
# ran=random.rand(5)

# . randn():
# • This function is used to generate a random number
# between -1 to 1
# ran=random.randn(5)

# 10. copy():
# • It is an inbuilt method which is used to copy the
# entire content of one array to another variable ,
# so that the modification with respect to source
# variable will not affect destination variable.
var=np.array([1,23,45,12])
new_array=var.copy()
print(new_array)


# 11. view():
# • It is an inbuilt method which is used to copy an
# # array to another variable, but in this case
# modification with respect to array variable will
# affect destination variable.
s=np.array([1,2,31,12,11])
ar=s.view()
