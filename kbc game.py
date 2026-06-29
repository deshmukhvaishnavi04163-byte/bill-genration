questions = [
    ["Which language was used to create Facebook?", "Python", "French", "JS", "PHP", 4],
    ["Who created Python?", "Dennis Ritchie", "Guido van Rossum", "James Gosling", "Bjarne Stroustrup", 2],
    ["Which company developed Java?", "Microsoft", "Apple", "Google", "Sun Microsystems", 4],
    ["Which is the smallest country in the world?", "San Marino", "Monaco", "Malta", "Vatican City", 4],
    ["Who is known as the father of computer?", "Bill Gates", "Charles Babbage", "Elon Musk", "Mark Zuckerberg", 2]
]

levels = [1000, 2000, 3000, 4000, 5000]

money = 0

for i in range(len(questions)):
    question = questions[i]

    print(f"\nQuestion for Rs.{levels[i]}")
    print(question[0])
    print(f"1. {question[1]}    2. {question[2]}")
    print(f"3. {question[3]}    4. {question[4]}")

    reply = int(input("Enter your answer (1-4): "))

    if reply == question[-1]:
        print(f"✅ Correct Answer! You have won Rs.{levels[i]}")
        money = levels[i]

        # Milestone amounts
        if i == 2:
            money = 2000
        elif i == 4:
            money = 4000

    else:
        print("❌ Wrong Answer!")
        break

print(f"\n🏆 You are taking home Rs.{money}")