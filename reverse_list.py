numbers=list(map(int,input().split()))
rev=numbers[::-1]
print(rev)
#program 2- without reverse(),slicing()
numbers=list(map(int,input().split()))
rev=[]
for i in range(-1,len(numbers)-1,-1):
    rev.append(numbers[i])

print(rev)
