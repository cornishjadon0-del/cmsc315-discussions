"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # iterates over each pair in the list swapping them if the first element is greater than the second
    for i in range(len(lst) - 1):
        for j in range(len(lst) - i - 1):
            if lst[j] > lst[j+1]:
                t = lst[j]
                lst[j] = lst[j+1]
                lst[j + 1] = t
    return lst



def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    length = len(lst)
    if length <= 1: # recursive calls end when the length of list is 1 or less
        return lst
    leflst = lst[:length//2] # splits list into left half
    rlst = lst[(length//2):] # right half
    # calls merge using the output of mergesort(leftlst) and mergesort(rightlist) which each call
    # merge with smaller and smaller lists untill merge returns a list with sorted elements
    return merge(merge_sort(leflst),merge_sort(rlst))





def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    leftStart = 0 # start index of left list
    rightStart = 0 # start index of right
    leftEnd = len(left) - 1 # last index of left list
    rightEnd = len(right) - 1 # last index of right list
    mergedlst = [] # list to be appended to
    # compares elements of left list and right list then appends the smallest to the list
    # moves to the next element of the list which had the smaller element ends when one list runs out of elements
    while leftStart <= leftEnd and rightStart <= rightEnd:
        if left[leftStart] <= right[rightStart]:
            mergedlst.append(left[leftStart])
            leftStart+=1
        else:
            mergedlst.append(right[rightStart])
            rightStart+=1
    # while loop for if left is still full
    while leftStart <= leftEnd:
        mergedlst.append(left[leftStart])
        leftStart+=1
    # while loop for if right is still full
    while rightStart <= rightEnd:
        mergedlst.append(right[rightStart])
        rightStart+=1
    return mergedlst

def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")
    lst = [4,7,2,56,23,30,99,34]
    lsttwo = [36,96,20,60,41,82,98,27,53]

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print(f"Data Set 1: {lst}")
    print(f"Sorted Using Bubble Sort: {bubble_sort(lst)}")
    print(f"Sorted using Merge Sort: {merge_sort(lst)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print(f"Data Set 2: {lsttwo}")
    print(f"Sorted Using Bubble Sort: {bubble_sort(lsttwo)}")
    print(f"Sorted using Merge Sort: {merge_sort(lsttwo)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.
    slst = [0,1,2,3,4,5,6,7,8]
    elst = []
    print("\n=== EDGE CASE TESTS ===")
    print(f"Using bubbleSort on a sorted list: {bubble_sort(slst)}")
    # even though the list is already sorted bubble sort completes in the same amount of time
    print(f"Using mergeSort on a sorted list: {merge_sort(slst)}")
    # merge sort also finishes sorting the list in the same amount of time regardless of if the list starts sorted
    print(f"Using bubbleSort on an empty list: {bubble_sort(elst)}")
    # bubble sort is unable to begin the for loop when the size of the list is 0 so it returns the empty list
    print(f"Using mergeSort on an empty list: {merge_sort(elst)}")
    # merge sort reaches its exit condition immediately and returns the list unchanged



if __name__ == "__main__":
    main()