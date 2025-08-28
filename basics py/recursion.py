def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))  # Output: 120


# ex2
def recursion(n):
    if n == 2:
        return 1 
    else:
        return n* recursion(n-1)
print(recursion(8))  
'''recursion(8)
= 8 * recursion(7)
= 8 * (7 * recursion(6))
= 8 * 7 * recursion(6)
= 8 * 7 * 6 * recursion(5)
= 8 * 7 * 6 * 5 * recursion(4)
= 8 * 7 * 6 * 5 * 4 * recursion(3)
= 8 * 7 * 6 * 5 * 4 * 3 * recursion(2)
= 8 * 7 * 6 * 5 * 4 * 3 * 1   ← base case hit (return 1)

Final:
= 8 × 7 × 6 × 5 × 4 × 3 × 1  
= **20160**''' 

# ex3
def recursion(n):
    if n == 0: 
        return 3 
    else:
        return n * recursion(n - 1)

print(recursion(8))
'''recursion(8)
= 8 * recursion(7)
= 8 * 7 * recursion(6)
= 8 * 7 * 6 * recursion(5)
= 8 * 7 * 6 * 5 * recursion(4)
= 8 * 7 * 6 * 5 * 4 * recursion(3)
= 8 * 7 * 6 * 5 * 4 * 3 * recursion(2)
= 8 * 7 * 6 * 5 * 4 * 3 * 2 * recursion(1)
= 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1 * recursion(0)
= 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1 * 3   ← base case hit (return 3)
'''