height = [4,2,0,3,2,5]

n = len(height)

total=0
# brute force
# for i in range(n):

#     left_max = 0
#     for j in range(i,-1,-1):
#         left_max = max(left_max,height[j])

#     right_max = 0

#     for j in range(n):
#         right_max=max(right_max,height[j])

#     print(left_max,right_max)

#     print(min(left_max,right_max)-height[i])

#     total += (min(left_max,right_max)-height[i])

# print(total)

# optimize

pmax = [0]*n
smax =[0]*n

pmax[0]=height[0]
for i in range(1,n):
    pmax[i] = max(pmax[i-1],height[i])

smax[n-1] = height[n-1]

for i in range(n-2,-1,-1):
    smax[i]= max(smax[i+1],height[i])

print(pmax,smax)

for i in range(n):

    total += (min(smax[i],pmax[i])-height[i])


print(total)