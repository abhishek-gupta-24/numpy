import numpy as np
import time

# ------------------ Example of creating a numpy array and performing operations

# arr_1 = np.array([1, 2, 3])
# arr_2 = np.array([[4, 5, 6],[23,4,5]])
# print(arr_1)
# print(arr_2)


# ------------------ time calculation for creating a numpy array vs a list

# start=time.time()
# list_1=[2*i for i in range(1000000)]
# end=time.time()
# print("Time taken to create list_1:", end - start)


# start=time.time()
# arr_3 = np.arange(1000000) * 2
# end=time.time()
# print("Time taken to create arr_3:", end - start)



# ------------------ creating a numpy array with zeroes and ones

# zeros=np.zeros((3, 4))
# print("Array of zeros:\n", zeros)

# ones=np.ones((2, 3))
# print("Array of ones:\n", ones)

# full=np.full((2, 3), 7)
# print("Array filled with sevens:\n", full)

# random_array=np.random.random((2, 3))
# print("Array with random values:\n", random_array)

# sequence_array=np.arange(10, 30, 5)
# print("Array with a sequence of numbers:\n", sequence_array)



#-------------------vector, matrix, and tensor examples

# vector = np.array([1, 2, 3])
# print("Vector 1:", vector)

# matrix= np.array([[4, 5, 6], [7, 8, 9]])
# print("Matrix:\n", matrix)

# tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# print("Tensor:\n", tensor)


#------------------- properties: shape, size, dtype, and dimension of a numpy array
# arr=np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# print("shape of arr:", arr.shape)
# print("size of arr:", arr.size)
# print("dtype of arr:", arr.dtype)
# print("dimension of arr:", arr.ndim)



#------------------- reshaping a numpy array

arr=np.arange(12)
print("Original array:", arr)

reshaped_arr=arr.reshape(3,4)
print("Reshaped array:\n", reshaped_arr)

flattened_arr = reshaped_arr.flatten()
print("Flattened array:", flattened_arr)


# returns view instead of original copy
raveled_arr = reshaped_arr.ravel()
print("Raveled array:", raveled_arr)


#trnspose of the array
transposed_arr = reshaped_arr.T
print("Transposed array:\n", transposed_arr)