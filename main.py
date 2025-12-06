LIST

1 - misol

numbers = [7, 2, 5, 9, 10, 1, 4]
print(numbers)
new_list = []

for i in range(len(numbers)):
    new_list.append(numbers[i] * i)

print(new_list)

2 - misol

words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

first_longest = max(words, key=len)

second_longest = None
max_len = len(first_longest)

for word in words:
    if len(word) < max_len:
        if (second_longest is None) or (len(word) > len(second_longest)):
            second_longest = word

print("1-chi eng uzun so‘z:", first_longest)
print("2-chi eng uzun so‘z:", second_longest)

3 - misol

matn = input("matn kirit: ")

for i, harf in enumerate(matn, start=1):
    print(f"{i} - {harf}")

4 - misol

ism = input("ism kiriting: ")

if len(ism) <= 2:
    print(ism)
else:
    birinchi = ism[0]
    oxirgi = ism[-1]
    orta = "X" * (len(ism) - 2)
    print(birinchi + orta + oxirgi)
