# Arrays (Called list in python).
# The most common Data Structures we are going to use next to hashmaps.

arr = [1,2,3]
# Arrays or list in python are dynamic by default.

# Can be used as Stack.
arr.append(4)
arr.append(5)
print(arr)

# we can remove the stacked items from a array and also store them if possible.
popped = arr.pop()
print(popped)
print(arr)


# Above methods have a O(1) Operations during runtime.
# Whereas the below insert has a o(n) Operations during runtime.
arr.insert(1,7) #Index and value. 
print(arr)

# But this method is not O(n) times operations, To index in an array. -> 
arr[0] = 10
arr[3] = 0
print(arr)
# These operations are constant time operations.

print("***************************")

# Initialize arr of size n with default value of 1.
n = 5
arr = [1] * n
print(arr)
print(len(arr))

print("***************************")

# Careful: -1 is not out of bounds,
# it's the last value.
arr = [1,2,3]
print(arr[-1])

# Indexing -2 is the second to last value, etc.
print(arr[-2])

# Sublists (aka Slicing)
arr = [1,2,3,4]
print(arr[1:3])

# Similar to for-loop ranges, last index is non-inclusive.
print(arr[0:])
print(arr[0:4])

# Unpacking
a,b,c = [1,2,3]
print(a,b,c) # When we are doing a list of pairs.
# Be careful the number of variables on LHS should match the num of items on the RHS.

print("***************************")

# Loop through arrays.
nums = [1,2,3]

# Using index
for i in range(len(nums)):
  print(nums[i])

# Without index.
for n in nums:
  print(n)

# With index and Value.
# Both i and n will be unpacked. 
# First i will be unpacked with respective index and later n will be unpacked with respective value.
for i,n in enumerate(nums):
  print("index =",i,"value =",n)

print("***************************")

# Loop through multiple arrays simultaneously 
# With unpacking
nums1 = [1,3,5]
nums2 = [2,4,6]
for n1,n2 in zip(nums1,nums2): # With a helper function "zip".
  print(n1,n2)

# ZIP will take the values from nums1 and nums2 and make pairs and combine it together and then unpack it later when called.

# Reverse in Array
nums = [1,2,3]
nums.reverse()
print(nums)

reversed_list = []
for i in range(len(nums)-1,-1,-1): #Start,stop,step
  reversed_list.append(nums[i])

print(reversed_list)

print("***************************")

# Sorting in Array
arr = [5,4,7,3,8]
# Ascending order by default.
arr.sort()
print(arr) 
# Desending order:
arr.sort(reverse=True)
print(arr)

# sorted(arr) -> Outputs or returns a newly sorted list .
# Where as arr.sort() -> Sorts the existing list.
print(sorted(arr))

# Strings are sorted by alphabetical order.
names = ["Rafaath","aman","Aman","rafaath"]
names.sort()
print(names)

# reverse
names.sort(reverse=True)
print(names)


# Custom Sort (by length of string).
# lambda is basically a function without a name.
# By default the sort will be in asending order.
names.sort(key=lambda x:len(x))
print(names)


