li = [1,3,0,0,0,4,2,8,9,0]
j=0
for i in range(len(li)):
    if li[i]!=0:
        li[j],li[i] = li[i],li[j]
        j+=1
print(li)