def insertionsort(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=i 
        arr[j+1]=key
    return arr
arr=[2,5,10,6,74]
print(insertionsort(arr))
        