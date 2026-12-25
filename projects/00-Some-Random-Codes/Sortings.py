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

#Insertion Sort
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
print(f"Which sorting do you want to perform: ")
print(f"Please select on of these:")
print("--> Selecion Sort [1]")
print("--> Insertion sort [2]")
choice = int(input("Your Choice: "))

if (choice == 1 ):
    print(f"The sorted array using Selection sort is: {sel_sort}")
elif(choice == 2):
    print(f"The sorted array using Insertion sort is: {ins_sort}")





