# 21
print(list(map(lambda x: x[0]*x[1], [(2, 3), (4, 5)])))

# 22
print(list(filter(lambda x: x == x[::-1], ["121", "hello", "44"])))

# 23
print(sorted(["apple", "hi", "banana"], key=lambda x: len(x)))

# 24
print(list(map(lambda x: x.lower(), ["HELLO", "WORLD"])))

# 25
print(list(filter(lambda x: sum(map(int, x)) > 10, ["123", "45", "99"])))

# 26
print(list(map(lambda x: x.replace("a", "@"), ["data", "lambda"])))

# 27
print(sorted([12, 3, 45, 28], key=lambda x: int(str(x)[-1])))

# 28
print(list(map(lambda x: x.split(), ["hello world", "python lambda"])))

# 29
print(list(filter(lambda x: x > sum([1, 2, 3]), [3, 6, 7, 10])))

# 30
print(list(map(lambda x: x[1], enumerate(["a", "b", "c"])))))
