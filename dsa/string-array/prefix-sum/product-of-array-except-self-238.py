# Input: 
nums = [1,2,3,4]
# Output: [24,12,8,6]

n=len(nums)

# =============================brute force==========================

# for i in range(n):
#     product = 1
#     for j in range(n):
#         if i==j:
#             continue
#         product *= nums[j]
#     print(product)

# ======================= optimize approch =============================
lprod = [0]* n 
rprod =[0]*n

lprod[0]= nums[0]
for i in range(1,n):
    lprod[i] = lprod[i-1] * nums[i]

rprod[n-1] =nums[n-1]

for i in range(n-2,-1,-1):
    rprod[i] = rprod[i+1] * nums[i]

print(lprod,rprod)
ans = [0]*n
ans[0]= rprod[0]
ans[n-1]= lprod[n-2]
for i in range(1,n-1):
    ans[i] = lprod[i-1] * rprod[i+1]

print(ans)



