import random
list1 = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
choice_word = random.choice(list1).lower()
word_lenght = len(choice_word)

stage = [r"""
             +-----+
             |     |
                   |
                   |
                   |
                   |
                   |
                   |
                   |
         ===========
         """,
         r"""
            +-----+
            |     |
            0     |
                  |
                  |
                  |
                  |
                  |
                  |
         ==========
         """,
         r"""
            +-----+
            |     |
            0     |
            |     |
                  |
                  |
                  |
                  |
                  |
         ==========
         """,
         r"""
            +-----+
            |     |
            0     |
           /|     |
                  |
                  |
                  |
                  |
                  |
                  |
          ==========
          """,
          r"""
            +-----+
            |     |
            0     |
           /|\    |
                  |
                  |
                  |
                  |
                  |
         ==========
         """,
         r"""
            +-----+
            |     |
            0     |
           /|\    |
           /      |
                  |
                  |
                  |
                  |
                  |
         ==========
         """,
         r"""
            +-----+
            |     |
            0     |
           /|\    |
           / \    |
                  |
                  |
                  |
                  |
         =========="""]


print(f"the choicne word is {choice_word}")
display= []
for _ in range(word_lenght):
    display += "_"
    

chance = 7

print("welcome to hangman")
print(stage[7 - chance])
print("".join(display))
while "_" in display and chance > 0:
    guess = input("guess a letter: ").lower()
    if len(guess) > 1:
        guess = guess[0]
        print(f"Please enter a single letter{guess}")
        continue
    if guess in choice_word:
        for position in range(word_lenght):
            letter = choice_word[position]
            if letter == guess:
                display[position] = letter
        print("Good guess!")
        print(" ".join(display))
        
    else:
        chance -= 1
        print(f"Wrong guess! You have {chance} chances left.")
        print(" ".join(display))
    
if "_" not in display:
    print("You win!")
else:
    print("You lose! The word was:", choice_word)
        
        