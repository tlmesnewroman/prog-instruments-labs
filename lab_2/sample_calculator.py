# До
def factorial(self, n):
    return n * self.factorial(n - 1)

# После
def factorial(self, n):
    if n < 0:
        raise ValueError("Факториал отрицательного числа не определён")
    if n <= 1:
        return 1
    return n * self.factorial(n - 1)