n = int(input("Enter the no. of elements: "))
arr = []

for i in range(n):
    element = int(input(f"Enter the {i} array element: "))
    arr.append(element)

#selection sort
def selection_sort(arr):

    print(f"the array input is {arr}")

    for i in range(len(arr)):
        min_index = i
        for j in range(i+1,len(arr)):
            if(arr[j]<arr[min_index]):
                min_index = j

        temp = arr[min_index]
        arr[min_index] = arr[i]
        arr[i] = temp

    return arr        

def insertion_sort(arr):
    for i in range (1,len(arr)):
        key = arr[i]
        j = i-1
        while (j >= 0 and arr[j]> key):
            arr[j + 1] = arr[j] 
            j -= 1
        arr[j+1] = key

    return arr    

sel_sort = selection_sort(arr)
ins_sort = insertion_sort(arr)
print(f"The sorted array is {ins_sort}")    


