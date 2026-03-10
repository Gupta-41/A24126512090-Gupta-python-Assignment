class MyMath:
    def calculate(self, operation, n):
        if operation == "sum":
            return sum(range(1, n + 1))
        
        elif operation == "prime":
            primes = []
            num = 2
            while len(primes) < n:
                if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
                    primes.append(num)
                num += 1
            return primes

        elif operation == "fibonacci":
            series = [0, 1]
            while len(series) < n:
                series.append(series[-1] + series[-2])
            return series[:n]

        elif operation == "factorial":
            fact = 1
            for i in range(1, n + 1):
                fact *= i
            return fact
        
        else:
            return "Invalid Operation"

# Keyboard Input Tool
tool = MyMath()
print("\n--- Math Utility Tool ---")
print("Options: sum, prime, fibonacci, factorial")
op = input("Enter operation: ").strip().lower()
val = int(input("Enter value of n: "))

result = tool.calculate(op, val)
print(f"Result: {result}")
