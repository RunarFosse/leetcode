class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n

        # Store the discount as the net price factor instead
        self.priceFactor = (100 - discount) / 100

        # Create a map between products and prices
        self.priceOf = {product: price for product, price in zip(products, prices)}

        # Keep count of the current customer
        self.customer = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        # Increment the current customer counter
        self.customer = (self.customer + 1) % self.n

        # If the customer is an n'th customer, give them the discount price
        multiplier = self.priceFactor if self.customer == 0 else 1

        # Compute this customer's bill
        bill = 0
        for id, quantity in zip(product, amount):
            bill += self.priceOf[id] * quantity * multiplier

        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)