
#Recursive Binary Search

def rBinarySearch(arr, val):
    
    if not arr:
        return False

    mid = len(arr) // 2

    
    if arr[mid] == val:
        return True

   
    if val < arr[mid]:
        return rBinarySearch(arr[:mid], val)

    
    return rBinarySearch(arr[mid + 1:], val)



print(rBinarySearch([1, 3, 5, 6], 4))       # False
print(rBinarySearch([4, 5, 6, 8, 12], 5))   # True


#Greatest Common Factor - rGCF

def rGCF(a, b):
   
    if b == 0:
        return a
    
    
    return rGCF(b, a % b)



print(rGCF(123456, 987654))  