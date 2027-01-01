#B1
import random
import urllib.request

def get_random_letter():
    vowels = 'aeiou'
    consonants = 'bcdfghjklmnpqrstvwxyz'

    letters = []
    for i in range(10):
        if random.choice([True, False]):
            letters.append(random.choice(vowels))
        else:
            letters.append(random.choice(consonants))
    return letters
print(get_random_letter())

#B2
def count_letters(letters):
    letter_count = {}
    for letter in letters:
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
    return letter_count

def can_build(word,counts):
    letter_count = counts.copy()
    for letter in word:
        if letter not in letter_count:
            return False
        letter_count[letter] -= 1
        if letter_count[letter] == 0:
            del letter_count[letter]
    return True

#B3
def check_word(word, counts):
    word = input("Enter a word: ")
    for letter in word:
        if letter not in counts:
            return False
    return can_build(word, counts)

#B4
def load_words():
    url = "https://raw.githubusercontent.com/dwyl/english-words/master/words.txt"
    response = urllib.request.urlopen(url)
    words = response.read().decode('utf-8').splitlines()
    return words

def find_longest_word(counts, words):
    longest_word = ""
    for word in words:
        if check_word(word, counts) and len(word) > len(longest_word):
            longest_word = word
    return longest_word

#B5
def calculate_score(longest_word, player_word):
    L = len(longest_word)
    l = len(player_word)
    S = 100 - (L - 1) * 10

    if S == 100:
        print("Perfect score! You found the longest word!")
    elif S >= 60:
        print(f"Good job! Your score is {S}")
    else:
        print(f"Your score is {S}. Keep trying!")
    
    
    