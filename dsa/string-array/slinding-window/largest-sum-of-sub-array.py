# arr = [2,1,5,1,3,2]
# k = 3
# n = len(arr)

# =========my brute for solution 1 ============
# max =0

# for i in range(n):
#     current =0
#     if  i + k > n:
#         break
#     current=0
#     print(f"start={i}, end={i + k}")
#     for j in range(i,i+k):
#         print(j)
#         current += arr[j]
#         print(current,"current")
#         print(max,"max in side")
#     if max <current:
#         max= current
#         current=0
# print(max)

#  ==================== brute force solution 2 =====================
# maxSum=0
# for i in range(n-k+1):
#     currentSum=0
#     for j in range(k):
#         currentSum += arr[j]
    
#     maxSum = max(currentSum,maxSum)
# print(maxSum)


#  ========= optimize ===============

arr = [2,1,5,1,3,2]
k = 3
n = len(arr)
current_sum = sum(arr[:k])
max_sum = current_sum
for i in range(k,n):
    print(arr[i])
    current_sum = current_sum + arr[i] - arr[i-k]
    max_sum = max(current_sum,max_sum)

print(max_sum)


