import numpy as np

#FROM LIST
'''
lst=[1,2,3,4]
arr=np.array(lst)
print(type(arr))
'''

#FOR 2d 
'''
lst2d=([1,2,3,4],[3,4,5,6])
arr2d=np.array(lst2d)
print(arr2d)
'''
#2D AND 3D ARRAY 
'''
arr=np.array([[1,2,3],[2,3,4],[3,4,5],[5,6,7]]) #2d array
print("2d array",arr)

arr=np.array([[[1,2,3],[2,3,4],[3,4,5],[5,6,7]]]) #3d
print("3d array",arr)
'''

'''
2d ra 3d bich difference vaneko , 2d ko element lai access garna row ra column
bata sakinxa , tara 3d lai access garna row ra column sanga sangai layer pani 
thaha hunu parxa.
in short , 2d vaneko normal array ho ,3d vaneko normal array ko different group
jasto but teslai 2d na vanera layer vaneko ho  
'''
#SPECIAL ARRAYS
#ZEROS
'''
zero=np.zeros((3,3))
print(zero)
'''

#ONES
'''
one=np.ones((7,6))
print(one)
'''
#ARRANGE
'''
arr=np.arange((20))
print(arr)
'''
#RANDOM
#RANDOM.RAND
'''
rand=np.random.rand(2)
print("one dimension random number:",rand)

rand2=np.random.rand(2,3)
print("two dimensional random number:\n",rand2)
'''
#RANDOM.RANDINT
'''
randint=np.random.randint(1,10,2) #yeha 1 dekhi 10 samma ,2 wota number randomly choose garxa
print(randint)
'''

#ARRAY PROPERTIES
'''
arr=np.array([[1,2,3,4],[2,3,4,5],[7,8,9,10],[4,5,6,7],[3,2,4,6]])
print(arr)
'''
'''
print("Shape of this array:",np.shape(arr))
print("Number of dimension for this array:",np.ndim(arr))
print("size of this array:",np.size(arr)) #size vannale no. of elements
'''
#another way
'''
print("shape of this array:",arr.shape)
print("size of the array:",arr.size)
print("no. of dimension of array:",arr.ndim)
print("datatype of elements in array:",arr.dtype)
'''

#ARRAY OPERATION
'''
a=np.array([[1,2,3,4],[3,4,5,6]])
b=np.array([1,6,7,9])

print("addition: \n",a+b)
print("multiplication: \n",a*b)
print("Division: \n",a/b)
print(b+10)         
print(b*10)

print("Dot Product:",np.dot(a,b))
'''
#ARRAY INDEXING
'''
arr=np.array([[1,2,3,4],[7,3,4,5],[5,6,7,8]])
print("acess 1:\n",arr)
print("acess 2:",arr[0,1]) # 0 row ko column 1
print("acess 3:",arr[:,2])# 2 column ko sabai row(all row,2th column)
print("acess 4:\n",arr[1:3,0:2]) #yeha row 1st dekhi 3rd samma , column 0th dekhi 2nd samma janxa
#yeha 1st ra 2nd row ani 0th ra 1st column ko auxa
print("acess 5:\n",arr[0:3,:3]) #yeha row 0th dekhi 3rd samma vannale(0-2), column 0th dekhi 3rd vannale(0-2)
# :3 vannale (0:3) nai ho
'''
'''
arr=np.array([1,2,3,4])
print(arr[:1]) #:means start from beginning,(beginning to 1) i.e arr[0]
print(arr[:-1]) # -1 means last i.e from beginning to last,i.e arr[o to 2]
print(arr[:-2]) #-2 means second last
print(arr[::-1]) #:: means reverse ,-1 means 1 step le reverse hunxa
print(arr[::-2])# -2 means two step le reverse hunxa and so on
'''

#MATHEMATICAL FUNCTION
'''
lst=[1,2,3,4]
a=np.array(lst)
print("Array:",a)
print("Maximum :",np.max(a))
print("sum:",np.sum(a))
print("Square root:",np.sqrt(a))
print("power by 2:",np.pow(a,2))
print("Mean:",np.mean(a))
'''

#BROADCASTING
'''
a=np.array([1,2,3,4])
a=a+10 #here 10 is broadcast to [10, 10, 10]
print(a) # output->[11,12,13,14]
'''

#RESHAPE
'''
a=np.arange(20)
print(a)

a=a.reshape(4,5)
print(a)
'''
'''
a=np.arange(20).reshape(4,5)
print(a)
b=np.random.randint(1,100,12)
print(b)
print(b.reshape(4,3))
'''