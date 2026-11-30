class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.d = discount
        self.p = dict(zip(products, prices))
        self.c = 0

    def getBill(self, product, amount):
        self.c += 1
        b = sum(self.p[x] * y for x, y in zip(product, amount))
        if self.c % self.n == 0:
            b *= (100 - self.d) / 100
        return b