
def add(a: int, b: int) -> int:
    return a + b

def divide(a: int, b: int) -> int:
    if b == 0:
        raise ZeroDivisionError("division by zero is not allowed !")
    return a / b