import numpy as np
import random

count = int (input('Enter the count of Alzahra Univ Welcoming statements : '))
for i in range(count):
      print(f'hello from Alzahra univ {i+1}')

print(f"the current numpy version is : {np.__version__}")
print(f"Test : numpy will generate an integer between 1 and <10 ==> Result = {np.random.randint(1,10)}")
# print(random.randint(1,9)) # including 9