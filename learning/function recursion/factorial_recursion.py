# -------------------------------
# FACTORIAL USING RECURSION
# -------------------------------

# ✅ What is Recursion?
# Recursion is a process where a function calls itself.
# It is often used to solve problems that can be broken into smaller sub-problems.

# ✅ Example: Factorial using recursion

def factorial(n):
    # Base condition: stops the function from calling itself endlessly
    if n == 0 or n == 1:
        return 1
    else:
        # Recursive call: function calls itself with a smaller value
        return n * factorial(n - 1)

# Calling the function
a = factorial(5)  # 5! = 5 × 4 × 3 × 2 × 1 = 120
print(a)  # Output: 120
