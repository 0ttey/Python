def no_one(string, letter):
    numbers = 0
    for letters in string:
        if letters == letter:
            numbers += 1
    print(numbers)

no_one("michael", "a")