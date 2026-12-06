# 5. QUICK SORT
# Idea : Pick a pivot. Smaller/equal go left, bigger go right.
#        Sort both sides, then join: smaller + [pivot] + bigger
# Time : Best O(n log n) | Average O(n log n) | Worst O(n^2)
#        (worst = bad pivot, e.g. already sorted list)
# Space: O(n) for this simple version (in-place version: O(log n))
# Remember: arr[1:] skips pivot, [pivot] in brackets to join with +
# ---------------------------------------------------------
def quick_sort(arr):
    if len(arr) <= 1:                      # base case
        return arr

    pivot = arr[0]                         # first number as pivot
    smaller = []
    bigger = []

    for x in arr[1:]:                      # every number except pivot
        if x <= pivot:
            smaller.append(x)
        else:
            bigger.append(x)

    return quick_sort(smaller) + [pivot] + quick_sort(bigger)