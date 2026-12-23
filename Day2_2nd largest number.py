a=[4,7,2,7,5]
a=list(set(a))
a.sort()
if len(a) < 2:
    print(None)
else:
print(a[-2])
