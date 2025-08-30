def binary_search(arr, left, right, target):
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def exponential_search(arr, target):
    n = len(arr)
    
    if arr[0] == target:
        return 0
    
    index = 1
    while index < n and arr[index] <= target:
        index *= 2
        
    

    return binary_search(arr, index // 2, min(index, n - 1), target)
arr = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
target = 16

result = exponential_search(arr, target)

if result != -1:
    print(f"Element {target} found at index {result}")
else:
    print("Element not found")



#Implementation of Exponential Search in OOP

class ExponentialSearch:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)

    def binary_search(self, left, right, target):
        while left <= right:
            mid = left + (right - left) // 2
            if self.arr[mid] == target:
                return mid
            elif self.arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def search(self, target):
        if self.arr[0] == target:
            return 0

        index = 1
        while index < self.n and self.arr[index] <= target:
            index *= 2

        return self.binary_search(index // 2, min(index, self.n - 1), target)
arr = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
target = 16

exp_search = ExponentialSearch(arr)   # create object
result = exp_search.search(target)    # call method

if result != -1:
    print(f"Element {target} found at index {result}")
else:
    print("Element not found")

