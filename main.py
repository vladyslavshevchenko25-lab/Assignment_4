# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

# training_session___
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "colors": ["red", "blue", "green"]
}
# print(thisdict["colors"][0])

# new_dict = dict(name = "vlad", age = 18, education = "KSE")
# print(new_dict["name"], new_dict["age"])

# print(thisdict.keys())
# print(thisdict.values())
# print(thisdict.items())

# print(thisdict["brand"])
# print(len(thisdict))

# for i in thisdict:
#     print(f"{i}: {thisdict[i]}")
# for x in thisdict.keys():
#     print(x)
# for i in thisdict.items():
#     print(i)
# for j in thisdict.values():
#     print(j)
#
# for x, y in thisdict.items():
#   print(x, y)

# functions____

def filter_even(numbers):
  for i in numbers:
    if i % 2 == 0:
      print(i, end=" ")

nums = [1, 2, 3, 4, 5, 6, 8, 10]
# filter_even(nums)


def power(base, exp=2):
  print(base**exp)
# power(4)
def longest_word(sentence):
  words = sentence.split()
  total = []
  for i in range(len(words)):
    total.append(len(words[i]))
  the_biggest = max(total)
  index_ = total.index(the_biggest)
  print(index_)
  print(total)
    # print(words)
# longest_word("lorem sdf werwe sgsdfg 345")
# longest_word("werwer werwer werwerw erwew")
# print(len("fsdfsk"))S


def custom_sum(*args):
  sum = 0
  for i in args:
    sum += i
  print(sum)
custom_sum(1, 2, 4, 5, 6, 7, 8, 9)