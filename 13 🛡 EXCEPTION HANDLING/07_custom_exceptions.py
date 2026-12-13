class InsufficientFundsError(Exception):
    pass


def widthdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError("Not enough balance!")
    print(f"Withdrawal of {amount} successful.")
    print(f"Remaining balance: {balance - amount}")


try:
    widthdraw(1000, 5000)
except InsufficientFundsError as e:
    print(f"Error name: {type(e).__name__}")
    print(f"Error: {e}")
    raise
except Exception as e:
    print(f"Error name: {type(e).__name__}")
    print(f"Error: {e}")
