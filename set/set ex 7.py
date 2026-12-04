# it returs only common elements in every different set
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
c = {30, 40, 50, 60}

a.intersection_update(b,c)
print(a)