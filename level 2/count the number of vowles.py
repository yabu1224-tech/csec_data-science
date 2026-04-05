def vowel_counter(word):
    count=0
    vowel="aeiou"
    for i in word:
        if i in vowel:
            count+=1
    return count
print(vowel_counter("data science"))