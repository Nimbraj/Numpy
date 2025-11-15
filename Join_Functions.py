# concatenate()
#   join two or more along an exisiting axis
import  numpy as np
a=np.array([[1,2,3],[4,5,6]])
b=np.array([[5,6,7],[12,4,6]])
result=np.concatenate((a,b),axis=0)
print(result)
result = np.concatenate((a, b), axis=1)
print(result)
