class Muliply:
    def __init__(self, numbers1, numbers2):
        self.numbers1 = numbers1
        self.numbers2 = numbers2

    def calculate_multiply(self):
        return self.numbers1 * self.numbers2
product1 = Muliply(2, 3)
print("The product is equal to :", product1.calculate_multiply())