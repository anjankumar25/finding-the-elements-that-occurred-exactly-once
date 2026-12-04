a=(10,20,30,40,50)
b=(22,44,21,55,82)
c=()
for i in a:
    if i not in b:
        if i not in c:
            c +=(i,)
                
for j in b:
    if j not in a:
        if j not in c:
            c+=(j,)
print(c)