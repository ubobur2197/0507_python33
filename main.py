class PrimeGenerator:
    def __init__(self):
        self.primes = []
        self.cursor = 0

    def generate(self, n):
        for num in range(2, n + 1):
            is_prime = True
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                self.primes.append(num)

    def get_primes(self):
        return self.primes

    def get_next_prime(self):
        if self.cursor < len(self.primes):
            prime = self.primes[self.cursor]
            self.cursor += 1
            return prime
        else:
            return None

    def reset(self):
        self.cursor = 0

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def get_n_primes(n):
    primes = []
    num = 2
    while len(primes) < n:
        if is_prime(num):
            primes.append(num)
        num += 1
    return primes

def main():
    generator = PrimeGenerator()
    generator.generate(100)
    print(generator.get_primes())
    print(generator.get_next_prime())
    generator.reset()
    print(generator.get_next_prime())
    print(get_n_primes(10))

if __name__ == "__main__":
    main()