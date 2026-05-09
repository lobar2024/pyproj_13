def curry(func):
    """Istalgan funksiyani curried holatga keltiradi."""
    import inspect
    n = len(inspect.signature(func).parameters)

    def curried(*args):
        if len(args) >= n:
            return func(*args[:n])
        return lambda *more: curried(*(args + more))
    return curried

@curry
def add(a, b, c):
    return a + b + c

@curry
def multiply(a, b):
    return a * b

if __name__ == "__main__":
    print(add(1)(2)(3))       # 6
    print(add(1, 2)(3))       # 6
    print(add(1)(2, 3))       # 6

    double = multiply(2)      # qisman qo'llash
    triple = multiply(3)
    print(double(5))          # 10
    print(triple(5))          # 15

    nums = [1, 2, 3, 4, 5]
    print(list(map(double, nums)))  # [2,4,6,8,10]
