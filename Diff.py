class Diff:
    def __init__(self, numbers1, numbers2):
        self.numbers1 = numbers1
        self.numbers2 = numbers2

    def calculate_diff(self):
        return self.numbers1 - self.numbers2
diff1 = Diff(5, 3)
print("The difference is equal to :", diff1.calculate_diff())