
class calculator:
    def __init__(self):
        self.operators = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: x / y,
        }

        self.precedence = {
            "+": 3,
            "-": 1,
            "*": 2,
            "/": 2,
        }
    
    def evaluate (self, expression):
        if not expression or expression.isspace():
            return None


if __name__ == "__main__":
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operator = input("Enter the operator (+, -, *, /): ")

    result = calculator(num1, num2, operator)
    print("Result:", result)
