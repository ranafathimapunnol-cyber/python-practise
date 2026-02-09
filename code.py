# # # def get_even_numbers(nums):
# # #     return [x for x in nums if x % 2 == 0]


# # # numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# # # even_numbers = get_even_numbers(numbers)


# # # print("Even numbers:", even_numbers)
# # # def char_frequency(text):

# # #     freq = {}
# # #     for ch in text:
# # #         if ch in freq:
# # #             freq[ch] += 1
# # #         else:
# # #             freq[ch] = 1
# # #     return freq


# # # string = "Apple", "banana", "Apple", "banana", "orange"
# # # result = char_frequency(string)
# # # print(result)

# # numbers = [1, 2, 3, 4, 5]
# # rev = []

# # for n in numbers:
# #     rev = [n] + rev

# # print("Reversed list:", rev)

# num = int(input("Enter a number: "))

# if num <= 1:
#     print("Not a prime number")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not a prime number")
#             break
#     else:
#         print("Prime number")

num = int(input("Enter a number: "))
for i in range(2, num):
    if num % i == 0:
        break
else:
    print("Prime number")
