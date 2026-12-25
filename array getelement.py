import numpy as np

a = np.array(
    [[[10, 20, 30],[40, 140, 60]],[[70, 80, 90],[100, 110, 120]]]
    )

print(a)


for i in np.nditer(a):
    print(i)
    