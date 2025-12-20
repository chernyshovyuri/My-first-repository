
# def sum(a:int, b:int) -> int:
#
#     sum = a + b
#
#     return sum
#
# sum = sum(2, 3)
#
# print(sum)

# def factorial(n):
#
#     result = 1
#     if n > 0:
#         for i in range(1, n):
#             result = result * i
#         return result
#
#     else:
#         return None
#
# rez = factorial(5)
#
# print(rez)

def sequence_sum(start: int, end: int) -> int or None:

    if start and end == "":  return None

    summ = 0

    for i in range(end):
        summ = summ + i

    return summ

summ = sequence_sum(4, 10)
print(summ)


def sequence_sum(start: int, end: int) -> int or None:

    if start and end == "":  return None

    summ = 0

    for i in range(start, end):
        summ = summ + i

    return summ

summ = sequence_sum(4, 10)
print(summ)










