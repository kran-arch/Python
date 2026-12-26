#There can be many bugs and improvements as these are only learning phase codes

def main():
    numb, n= array()
    if len(numb) != n:
        return 0 
    print("Which sorting do you want to perform: ")
    print("Please select on of these:")
    print("--> Exit [q]")
    print("--> Selecion Sort [1]")
    print("--> Insertion sort [2]")
    print(f"The input array is: {numb}")
    while True:
        choice = input("Your Choice: ")
        if choice == 'q':
            print("GoodBye!")
            break
        
        try:
            choice = int(choice)
        except ValueError:
            print("Please enter a valid number.")
            continue
        

        c = int(choice)        
        if c == 1:
            sel_sort = selection_sort(numb)            
            print(f"The sorted array using Selection sort is: {sel_sort}")
            break
        elif c == 2:
            ins_sort = insertion_sort(numb)            
            print(f"The sorted array using Insertion sort is: {ins_sort}")
            break
        else:
            print("Invalid choice")
            print("Please select from q/1/2")
#array input 
def array():
    numb = []    
    n = int(input("Enter the no. of elements: "))    
    for i in range(n):
        element = input(f"Enter the {i} array element: ")
        try:
            element_int=int(element)
        except ValueError:
            print("Please enter integer value!")
            break
        numb.append(element_int)
    return numb , n

#selection sort
def selection_sort(numb):
   
    for i in range(len(numb)):
        min_index = i
        for j in range(i+1,len(numb)):
            if(numb[j]<numb[min_index]):
                min_index = j

        temp = numb[min_index]
        numb[min_index] = numb[i]
        numb[i] = temp

    return numb 

#Insertion Sort
def insertion_sort(numb):
    for i in range (1,len(numb)):
        key = numb[i]
        j = i-1
        while (j >= 0 and numb[j]> key):
            numb[j + 1] = numb[j] 
            j -= 1
        numb[j+1] = key

    return numb

main()            





