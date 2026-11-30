class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.cust_cnt = 0
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cust_cnt += 1
        subtot = 0
        for prod, qty in zip(product, amount):
            subtot += self.price_map[prod] * qty
        if self.cust_cnt % self.n == 0:
            subtot = subtot * ((100-self.discount)/ 100)
        return float(subtot)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)