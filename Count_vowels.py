def count_vowels(text):
    vowels = ["a", "e", "i", "o", "u"]
    vowels_found = 0
    for x in text:
        if x.lower() in vowels:
            vowels_found += 1
    return vowels_found

print(count_vowels("Python is Awesome"))
print(count_vowels("HELLO"))
print(count_vowels("xyz"))
print(count_vowels("fishing"))
