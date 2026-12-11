# https://leetcode.com/problems/container-with-most-water/description/


# Input: 
height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.

i=0
j = len(height) -1

max_water=0
while i<j: # going to cross each other

    width = j-i
    minHeight = min(height[i],height[j])
    water = width * minHeight

    max_water = max(max_water,water)

    if height[i] > height[j]:
        j -=1

    else:
        i +=1
print(max_water)
    


