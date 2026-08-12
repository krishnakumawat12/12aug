# calculator.py

import math


class ScientificCalculator:

    def __init__(self):
        self.history = []

    def calculate(self, expression):
        try:
            # Allowed mathematical functions and constants
            allowed = {
                "sqrt": math.sqrt,
                "sin": lambda x: math.sin(math.radians(x)),
                "cos": lambda x: math.cos(math.radians(x)),
                "tan": lambda x: math.tan(math.radians(x)),
                "log": math.log10,
                "ln": math.log,
                "factorial": math.factorial,
                "pi": math.pi,
                "e": math.e,
                "abs": abs,
                "round": round
            }

            result = eval(expression, {"__builtins__": {}}, allowed)

            self.history.append((expression, result))

            return result

        except ZeroDivisionError:
            return "Error: Cannot divide by zero."

        except ValueError:
            return "Error: Invalid mathematical value."

        except Exception:
            return "Error: Invalid expression."

    def show_history(self):
        if not self.history:
            print("\nNo calculation history.")
            return

        print("\n===== Calculation History =====")

        for i, (expression, result) in enumerate(self.history, 1):
            print(f"{i}. {expression} = {result}")


def show_menu():
    print("""
╔════════════════════════════════════╗
║       SCIENTIFIC CALCULATOR        ║
╠════════════════════════════════════╣
║  +  Addition                       ║
║  -  Subtraction                    ║
║  *  Multiplication                 ║
║  /  Division                       ║
║  ** Power                          ║
║  sqrt(x) Square Root               ║
║  sin(x) Sine                       ║
║  cos(x) Cosine                     ║
║  tan(x) Tangent                    ║
║  log(x) Logarithm                  ║
║  ln(x) Natural Log                 ║
║  factorial(x) Factorial            ║
║  pi  π                             ║
║  e   Euler's Number                ║
║                                    ║
║  history  Show History             ║
║  clear    Clear Screen             ║
║  exit     Exit Calculator          ║
╚════════════════════════════════════╝
""")


def main():

    calculator = ScientificCalculator()

    print("🚀 Welcome to Advanced Python Calculator!")

    while True:

        show_menu()

        expression = input("\nEnter calculation: ").strip()

        if expression.lower() == "exit":
            print("\nThank you for using the calculator! 👋")
            break

        elif expression.lower() == "history":
            calculator.show_history()
            continue

        elif expression.lower() == "clear":
            print("\n" * 50)
            continue

        if not expression:
            print("Please enter an expression.")
            continue

        result = calculator.calculate(expression)

        print(f"\n👉 Result: {result}")


if __name__ == "__main__":
    main()