# 1 - misol
diff_abs = lambda a, b: abs(a - b)
print(diff_abs(7, 12))
print(diff_abs(12, 7))

# 2 - misol
to_title = lambda s: s.title()
print(to_title("salom dunyo"))

# 3 - misol
compare = lambda a, b: "a > b" if a > b else ("a < b" if a < b else "a = b")
print(compare(5, 3))
print(compare(2, 7))
print(compare(4, 4))

# 4 - misol
half_int = lambda x: x // 2
print(half_int(7))
print(half_int(10)) 

# 5 - misol
count_items = lambda lst: len(lst)
print(count_items([1, 2, 3, 4]))
print(count_items([]))
