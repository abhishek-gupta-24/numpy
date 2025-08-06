import numpy as np
import matplotlib.pyplot as plt

sales_data = np.array([
    [101, 15000, 16000, 17000, 18000],
    [102, 20000, 21000, 22000, 23000],
    [103, 25000, 26000, 27000, 28000],
    [104, 30000, 31000, 32000, 33000],
]
)
#-----------saving a file in numpy
#np.save("sales_data.npy", sales_data)

#-------------loading file 

# load_data=np.load("sales_data.npy")
# print(load_data)


try:
    load_image = np.load("numpy-logo.npy",allow_pickle=True)
    plt.figure(figsize=(10, 5))
    plt.subplot(1,2,1)
    plt.imshow(load_image)
    plt.title("Numpy Logo")
    plt.grid(False)

    dark_image=1-load_image
    plt.subplot(1,2,2)
    plt.imshow(dark_image)
    plt.title("Numpy dark Logo")
    plt.grid(False)


    plt.tight_layout()
    plt.show()


except FileNotFoundError:
    print("File not found. Please ensure the file exists before loading.")
    load_image = None
