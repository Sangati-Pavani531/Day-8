a = list(map(int,input().split()))
a.sort()
highest1 = a[-1]*a[-2]*a[-3]
highest2 = a[0]*a[1]*a[-1]
print(max(highest1,highest2))