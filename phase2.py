## Numpy array operations
import numpy as np

#--------------------indexing and slicing a numpy array

# arr=np.array([1,2,3,4,5,6,7,8,9,10])
# print("Original array:", arr)
# print("Sliced array (elements 2 to 5):", arr[1:5])

# arr2d=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print("2D array:\n", arr2d)
# print("2D array:", arr2d[1,2])
# print("Sliced 2D array first row:\n", arr2d[1])
# print("Sliced 2D array first two rows:\n", arr2d[:2])
# print("Sliced 2D array first two rows and first two columns:\n", arr2d[:2, :2])


#----------------------sorting

# arr = np.array([3, 1, 2, 5, 4])
# print("Original array:", arr)
# print("Sorted array:", np.sort(arr))


# arr2d= np.array([[3, 1, 2], [5, 4, 6]])
# print("2D array:\n", arr2d)
# print("Sorted 2D array by column:\n", np.sort(arr2d, axis=0))
# print("Sorted 2D array by row:\n", np.sort(arr2d, axis=1))


#----------------------filtering
# arr=np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# print("Original array:", arr)
# filtered_arr = arr[arr > 5]
# print("Filtered array (elements greater than 5):", filtered_arr)

# mask=(arr % 5==0)
# filtered_arr2 = arr[mask]
# print("Filtered array (elements divisible by 5):", filtered_arr2)




#-------------WHERE CLAUSE

# arr=np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# print("Original array:", arr)
# filtered_arr = np.where(arr > 5, arr, -1)
# print("Filtered array (elements greater than 5, others replaced with -1):", filtered_arr)


# #-------add and remove data
# arr1= np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])  

# combined_arr = np.concatenate((arr1, arr2))


### array compatibility

# arr1 = np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])
# arr3 = np.array([7, 8, 9])

# print("Compatibility check:",arr1.shape == arr2.shape == arr3.shape)


#adding rows and columns
# arr2d = np.array([[1, 2, 3], [4, 5, 6]])
# print("Original 2D array:\n", arr2d)
# new_row = np.array([7, 8, 9])
# arr2d_with_new_row = np.vstack((arr2d, new_row))
# print("2D array after adding new row:\n", arr2d_with_new_row)
# new_col = np.array([[10], [11]])
# arr2d_with_new_col = np.hstack((arr2d, new_col))
# print("2D array after adding new column:\n", arr2d_with_new_col)


