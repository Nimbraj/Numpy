# unique()
# Here if we want get unique() element
# means we have to use this method
# syntax:-->
# new_var=np.unique(array_name,return_index
# =True,return_counts=True)
import numpy as np
t=np.array([1,2,3,4,5,6,7,3,5,90,8])
print(t)
# y=np.unique(t,return_index=True,return_counts=True)
# print(y)
# where():--> if we want search any array
# value means we can use where()
# :--> if the specified value is not
# present output should be empty
x=np.array([11,12,13,14,15,16,17,28,19,20])
print(x)
y=np.where(x==12)
print(y)
# array_split():--->
# if we want split equal array that time we
# can use this method
# but mandatory we have to use
# indices_or_sections

x=np.array([11,12,13,14,15,12,78,12])
y=np.array_split(x,10)
print(y)


# append()
# if we want to add any element into the array that time
# we can go for the append method.
a=np.array([1,12,3,4])
print(a)
x=np.append(a,99)
print(x)



# # insert()
# # if we want add any element in particular position that time
# c=np.array([1,12,3,4,5])
# print(c)
# x=np.insert(c,1,55)


# delete()
# if we want delete any particular element
# in the array
# we can use position and delete the
# element
# syntax:-->new_var=np.delete(previous_varn
# ame,position)
c=np.array([1,2,3,4,5])
d=np.delete(c,3)
print(d)