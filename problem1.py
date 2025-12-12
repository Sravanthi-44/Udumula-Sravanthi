class Calculator:
    def __init__(self, a, b, operation):
        self.a = float(a)
        self.b = float(b)
        self.operation = operation.lower()

    def calculate(self):
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "sub":
            return self.a - self.b
        elif self.operation == "mul":
            return self.a * self.b
        elif self.operation == "div":
            if self.b == 0:
                return "Error: Division by zero is not allowed"
            return self.a / self.b
        else:
            return "Invalid operation"


# Example usage:
a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
op = input("Enter operation (add / sub / mul / div): ")

calc = Calculator(a, b, op)
print("Result:", calc.calculate())
