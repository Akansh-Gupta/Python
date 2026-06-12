def menu():
    print("1. Aptitude")
    print("2. English")
    print("3. Mathematics")
    print("4. General Knowledge")
    print("5. Exit")

def question(subject):
    if subject == 1:
        print('''What is the next number in the series : 16,36,64,100,144,?
A) 121
B) 196
C) 169
D) 240''')

    elif subject == 2:
        print('''Which word does NOT belong with the others?  
A) Prosper 
B) Flourish
C) Languish
D) Enhance ''')

    elif subject == 3:
        print('''A clock strikes once at 1 o'clock, twice at 2 o'clock, and so on.  
If it strikes 13 times at 1 o'clock pm, how many times will it strike throughout 
the entire day (12:00 am to 11:59 pm)?
A) 78
B) 104
C) 130
D) 156''')

    elif subject == 4:
        print('''What is the largest ocean on Earth?
A) Pacific Ocean
B) Atlantic Ocean
C) Indian Ocean
D) Arctic Ocean''')

def bonus_score(total_score):
    if total_score == 10:
        return total_score
    elif total_score == 20:
        total_score += 2
        return total_score
    elif total_score == 30:
        total_score += 5
        return total_score
    elif total_score == 40:
        total_score += 10
        return total_score
    else:
        return total_score

def bonus_message(total_score):
    if total_score == 10:
        print("Bonus earned = 0")
    elif total_score == 20:
        print("Bonus earned = 2")
    elif total_score == 30:
        print("Bonus earned = 5")
    elif total_score == 40:
        print("Bonus earned = 10")
    else:
        print("No bonus for you")
        return total_score
def iq_score(total_score):
    if total_score >= 10 and total_score < 20:
        print("Your IQ level is below average")
    elif total_score >=20 and total_score < 30:
        print("Your IQ level is average")
    elif total_score >= 30 and total_score <40:
        print("You are intelligent!")
    elif total_score >= 40:
        print("You are a genius!")
    else:
        print("You need to re-appear in the test")

attempt = int(input("Enter the number of attempts :"))
if attempt > 1:
    print("You can attempt the test only once")
    quit()

print("\n**** Write your complete answer not just options ****")
total_score = 0

for subject in range(1, 5):
    print()
    menu()
    choice = int(input("Enter you choice :"))
    if choice == 5:
        quit("Application exited")
    print()
    question(subject)
    answer = input("Answer =").lower()

    if answer == "196" and choice == 1:
        total_score =+ 10
    elif answer.lower() == "languish" and choice == 2:
        total_score += 10
    elif answer == "156" and choice == 3:
        total_score += 10
    elif answer.lower() == "pacific ocean" and choice == 4:
        total_score += 10

print("\n\n******* RESULTS *******")
bonus_message(total_score)
final_score = bonus_score(total_score)
print("Total score =", final_score)
iq_score(total_score)