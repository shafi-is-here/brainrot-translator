def translate(word) :
    your_word = ""
    for letter in word :
        if letter in "AEIOU" :
            if letter.islower() :
                your_word = your_word + "g"
            else :
                your_word = your_word + "G"
        else :
            your_word = your_word + letter
    return your_word
print(translate(input("Enter your word :")))
