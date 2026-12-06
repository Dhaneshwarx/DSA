# ---------------------------------------------------------
# INSERTION SORT
# Idea : Like playing cards. Pick a number (key), shift bigger
#        numbers to the right, put the key in the gap.
# Time : Best O(n) | Average O(n^2) | Worst O(n^2)
# Space: O(1)
# Remember: save key first, while loop (unknown shifts),
#           finish with arr[j + 1] = key
# ---------------------------------------------------------


def insertion_sort(arr):
    for i in range(1, len(arr)):           # start from 2nd item
        key = arr[i]                       # card in hand
        j = i - 1                          # check to the left
        while j >= 0 and arr[j] > key:     # bigger number on left?
            arr[j + 1] = arr[j]            # shift it right
            j -= 1                         # move left
        arr[j + 1] = key                   # put card in the gap
    return arr