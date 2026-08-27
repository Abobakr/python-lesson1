import numpy as np
import random

count = int (input('Enter the count of Alzahra Univ Welcoming statements : '))
for i in range(count):
      print(f'hello from Alzahra univ {i+1}')

print(f"the current numpy version is : {np.__version__}")
# print(f"Test : numpy will generate an integer between 1 and <10 ==> Result = {np.random.randint(1,10)}")
# print(random.randint(1,9)) # including 9
x = np.random.randint(5,21)
print(f"random integer between 5 and 20: {x}")
y = random.randint(5,21) # including 20
print(f"random integer between 5 and 20: {y}")
sum = x + y
print(f"The sum of {x} and {y} is: {sum}")