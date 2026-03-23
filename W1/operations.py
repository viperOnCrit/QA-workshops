import math

def add(A,B):
    # add extra checks here for correct types
    return A + B

def subtract(A,B):
    # add checks for correct types
    return A - B
def multiply(A,B):
    # add checks for correct types
    return A * B

def divide(A,B):
    if B == 0:
        raise ZeroDivisionError("division by zero")
    # add checks for correct types
    return A / B

def sqrt(A):
    if A < 0:
        raise ValueError("sqrt of negatives are not allowed")
    return math.sqrt(A)


