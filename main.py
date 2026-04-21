class IteratorExample:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration


def main():
    data = [1, 2, 3, 4, 5]
    iterator = IteratorExample(data)
    for value in iterator:
        print(value)


def custom_next(iterator):
    try:
        return next(iterator)
    except StopIteration:
        return None


def iterate_over_list(data):
    iterator = iter(data)
    while True:
        value = custom_next(iterator)
        if value is None:
            break
        print(value)


def iterate_over_range():
    iterator = iter(range(10))
    while True:
        value = custom_next(iterator)
        if value is None:
            break
        print(value)


def iterate_over_string():
    data = "Hello, World!"
    iterator = iter(data)
    while True:
        value = custom_next(iterator)
        if value is None:
            break
        print(value)


def main2():
    print("Iterating over list:")
    iterate_over_list([1, 2, 3, 4, 5])
    print("\nIterating over range:")
    iterate_over_range()
    print("\nIterating over string:")
    iterate_over_string()


if __name__ == "__main__":
    main()
    main2()