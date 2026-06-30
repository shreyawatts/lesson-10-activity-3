# you have to a string as a input and you have to print how many vowels are there 


# for example 
# umbrella - 3 vowels


word = input("enter a word\n")
count = 0
vowel = 'aeiou'


for i in word:
    if i in vowel:
        count = count + 1

print(count)