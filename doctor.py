"""
Program: doctor.py
08.08.25
Developer: Stephanie DeMola
Simple app that asks how you are doing and will generate a random response. 
"""

import random

# Global variable of list objects with data that all function can share
hedges = ("Please, tell me more...", "Many of my patients tell me the same thing.", "Please, continue.", "Go on, go on...","You don't say...", "That's interesting...")

qualifiers = ("Why do you say that ", "You seem to think that ", "Can you explain why ")

replacement = {"I":"you", "me":"you", "my":"your", "we":"you", "us":"you", "mine":"yours", "am":"are", "are":"am", "you":"I"}

# Definition of the reply() function
def reply(sentence):
    """Build and returns a reply to the sentence passed to this function."""
    probability = random.randint(1,4)
    if probability == 1:
        return random.choice(hedges)
    else:
        return random.choice(qualifiers) + changePerson(sentence)

# Definition of the changePerson() function
def changePerson(sentence):
    """ Replace first-person words with second-person words"""
    words = sentence.split()
    replyWords = []
    for word in words:
        replyWords.append(replacement.get(word, word))
    return " ".join(replyWords)

# Definition of the main() function
def main():
    """Handles the interaction between patient and doctor."""
    print("\n\033[93mGood day, I hope you are well today.\033[0m")
    print("\nWhat can I do for you?")
    while True:
        sentence = input("\nEnter your response or type \033[91mQUIT\033[0m to exit ")
        if sentence.upper().strip() == "QUIT":
            input("\n\033[93mHave a great day! \n\033[96mPress ENTER to exit this program\033[0m")
            break
        else:
            print(reply(sentence))

# Global call to main() for program entry
if __name__ == '__main__':
    main()