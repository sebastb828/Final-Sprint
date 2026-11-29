""" This is a basic quiz program"""
__author__ = "Sebastian Bonilla-Diaz"


print("Welcome to the annual quiz show!")
print("You will be asked questions that vary in difficulty")
print("First give me your name")
player_name = input("Enter your name:")


print("Welcome", player_name, "lets begin!")


def question1():
    """ Ask a geography question with unlimited attempts"""
    print("------Easy Questions------")
    print("You have unlimited attempts")
    print("Name the biggest USA state by size ")
    # .lower was used so capitalization doesn't matter
    answer1 = input("Enter your answer:").lower()
    while answer1 != "alaska":
        print("Wrong answer", )
        print("Try again")
        answer1 = input("Enter your answer:").lower()

    print("Correct answer")
    return 1


def question2():
    """ Ask a math question with unlimited attempts"""
    print("What is 2+2 (Enter answer as a numeric value)")
    answer2 = input("Enter your answer:")
    while answer2 != "4":
        if not answer2.isdigit():
            print("You entered an invalid input. Please enter a number")
        else:
            print("Wrong answer", )
            print("Try again")
        answer2 = input("Enter your answer:")
    print("Correct answer")
    return 1


def question3():
    """ Asks a question a geography question with only one attempt"""
    print("-------Medium Questions------")
    print("You only get one attempt")
    print("What is the highest point on earth")
    answer3 = input("Enter your answer:").lower()
    if answer3 == "mount everest":
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question4():
    """ Asks to give a number between 2 and 5 with  one attempt"""
    print("Name a number between 2 and 5 (Enter answer as a numeric value)")
    answer4 = (input("Enter your answer:"))
    while not answer4.isdigit():
        print("You enter an invalid input. Please enter a number")
        print("Try again")
        answer4 = input("Enter your answer:")

    answer4 = int(answer4)
    if answer4 < 2 or answer4 > 5:
        print("Wrong answer")
        return 0
    elif answer4 == 3 or answer4 == 4:
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question5():
    """ Asks what two colors mixed create coral"""
    print("-------Hard Questions------")
    print("These questions are much harder")
    print("Name the color's that when mixed create the color coral")
    answer5 = input("Enter your answer:").lower()
    if "orange" not in answer5 or "pink" not in answer5:
        print("Wrong answer")
        return 0
    else:
        print("Correct answer")
        return 1


def question6():
    """ Ask the 2 largest planet in the solar system with only one attempt"""
    print("What are the two largest planets in our solar system?")
    answer6 = input("Enter your answer:").lower()
    if "jupiter" in answer6 and "saturn" in answer6:
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question7():
    """ Ask a chemistry question with only one attempt"""
    print("-------Extreme Questions------")
    print("What is the chemical symbol of Tungsten")
    answer7 = input("Enter your answer:").lower()
    if answer7 == "w":
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question8():
    """ Asks a question about language in South Africa with only one attempt"""
    print("What is the largest language in South Africa")
    answer8 = input("Enter your answer:").lower()
    if answer8 == "isiZulu".lower():
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question9():
    """Asks a question relating to geography with only one attempt"""
    print("-------Impossible Questions------")
    print("These question are impossible be warned")

    print("What is the most northern city on earth")
    answer9 = input("Enter your answer:").lower()
    if answer9 == "longyearbyen":
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def question10():
    """Asks about the third-smallest country with only one attempt"""
    print("What is the third smallest country")
    answer10 = input("Enter your answer:").lower()
    if answer10 == "nauru":
        print("Correct answer")
        return 1
    else:
        print("Wrong answer")
        return 0


def correct_answers(score):
    """ Gives feedback based on the questions correctly answered"""
    if score == 10:
        print("Perfect score good job!")
    elif score > 5:
        print("You did well!")
    elif score == 5:
        print("Not to bad! You got half right")
    else:
        print("Better luck next time!")


def main():
    """ Runs the quiz and gives the score"""

    score = 0
    score += question1()
    score += question2()
    score += question3()
    score += question4()
    score += question5()
    score += question6()
    score += question7()
    score += question8()
    score += question9()
    score += question10()
    print("Congratulations you've answered every question!")
    print("You got", score, "Out of 10 question correct")
    correct_answers(score)


if __name__ == "__main__":
    main()

print("I hope you had fun playing!")
print("Now here's a little present before you go!")
celebration = "You did it!"
for x in range(5):
    print(celebration)
