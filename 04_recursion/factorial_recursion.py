#Recursion
#A function keeps calling itself until a stopping condition is reached.
#Recursion is a technique where a function calls itself to solve a smaller version of the same problem.
"criteria"
#In recursion we have use base condition for finish fuction,
#Sub-problem condition must be applied for whole function.
#find the relation b/w sub problems

#factorial:

def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))


#Callstack (factorial works on stack memory. It is a data structure that follows the Last In First Out (LIFO) principle. When a function is called, its execution context is pushed onto the call stack. When the function returns.
