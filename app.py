# Introduction to GitHub
# This application checks grades

def grade_checker():
    score = int(input("Enter your score: "))

    if score < 0 or score > 100:
        print("That is an invalid score")
    elif score >= 90:
        print("Your grade is A")
    elif score >= 80:
        print("Your grade is B")
    elif score >= 70:
        print("Your grade is C")
    elif score >= 60:
        print("Your grade is D")
    elif score >= 50:
        print("Your grade is a PASS")
    else:
        print("That grade is a FAIL")

grade_checker()