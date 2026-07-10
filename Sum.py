class Sum:
    def __init__(self, numbers1, numbers2):
        self.numbers1 = numbers1
        self.numbers2 = numbers2

    def calculate_sum(self):
        return self.numbers1 + self.numbers2

sum1 = Sum(2, 3)
print("The sum is equal to :", sum1.calculate_sum())