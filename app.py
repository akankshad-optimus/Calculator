# app.py

"""
Calculator Application Entry Point
"""


from functions.add import add

def main():
    print("Welcome to the Calculator App!")
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    result = add(a, b)
    print(f"The sum of {a} and {b} is {result}.")

if __name__ == "__main__":
    main()
