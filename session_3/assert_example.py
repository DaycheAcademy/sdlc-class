
def withdraw(amount: float, balance: float):
    assert amount <= balance, "insufficient funds"
    return balance - amount

if __name__ == "__main__":
    print(withdraw(100, 80))




