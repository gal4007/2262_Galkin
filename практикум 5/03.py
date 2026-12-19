word = input().strip()
n = int(input())

replacements = {}
for _ in range(n):
    key = input().strip()
    value = input().strip()
    replacements[key] = value

for first_part in replacements:
    if word.startswith(first_part):
        second_part = word[len(first_part):]

        if second_part in replacements:
            print(replacements[first_part] + replacements[second_part])
            break