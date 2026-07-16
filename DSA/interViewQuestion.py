# question-1 : find missing number
my_list = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
    31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
    41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
    51, 52, 53, 54, 55, 56, 57, 58, 59, 60,
    61, 62, 63, 64, 65, 66, 67, 68, 69, 70,
    71, 72, 73, 74, 75, 76, 77, 78, 79, 80,
    81, 82, 84, 85, 86, 87, 88, 89, 90,
    91, 92, 93, 94, 95, 96, 97, 98, 99,100
]

def findMissing(list, n):
    sum1 = n * (n + 1) // 2
    sum2 = sum(list)
    print(f"The missing value is: {sum1-sum2}")


findMissing(my_list,100)

# Question-2: find pairs 
# Leetcode : two sum

def findpairs(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] == nums[j]:
                continue
            elif nums[i] + nums[j] == target:
                print(f"index: {i},{j}")

findpairs(my_list,12)

# Question-3: how to check if an array contains number in python
def findNumber(array,number):
    for i in range(len(array)):
        if array[i]==number:
            print(f"number found at index: {i}")

findNumber(my_list,10)

# Question-4: permutation

def permutation(list1,list2):
    if len(list1) != len(list2):
        return False
    list1.sort()
    list2.sort()
    if list1 == list2:
        return True
    else:
        return False

list1 = [1,2,3]
list2 = [1,3,2]

permutation(list1,list2)


