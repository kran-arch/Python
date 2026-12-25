#There can be many bugs and improvements as these are only learning phase codes

def main():
    list = array()
    print("Which sorting do you want to perform: ")
    print("Please select on of these:")
    print("--> Exit [q]")
    print("--> Selecion Sort [1]")
    print("--> Insertion sort [2]")
    print(f"The input array is: {list}")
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
            sel_sort = selection_sort(list)            
            print(f"The sorted array using Selection sort is: {sel_sort}")
            break
        elif c == 2:
            ins_sort = insertion_sort(list)            
            print(f"The sorted array using Insertion sort is: {ins_sort}")
            break
        else:
            print("Invalid choice")
            print("Please select from 0/1/2")
#array input 
def array():
    list = []
    n = int(input("Enter the no. of elements: "))    
    for i in range(n):
        element = int(input(f"Enter the {i} array element: "))
        list.append(element)
    return list    

#selection sort
def selection_sort():

    print(f"the array input is {list}")
    
    for i in range(len(list)):
        min_index = i
        for j in range(i+1,len(list)):
            if(list[j]<list[min_index]):
                min_index = j

        temp = list[min_index]
        list[min_index] = list[i]
        list[i] = temp

    return list 

#Insertion Sort
def insertion_sort(list):
    for i in range (1,len(list)):
        key = list[i]
        j = i-1
        while (j >= 0 and list[j]> key):
            list[j + 1] = list[j] 
            j -= 1
        list[j+1] = key

    return list

main()            





