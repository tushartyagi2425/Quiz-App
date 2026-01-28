def run_quiz():
    score= 0
    questions=[
        {
            "q":"what is the capital of India",
            "options":["A)Delhi","B)Mumbai","C)Kolkata","D)Chennai"],
            "answer":"A)Delhi"
        },
        {
            "q":"what is the capital of USA",
            "options":["A)New York","B)Washington DC","C)Los Angeles","D)Chicago"],
            "answer":"B)Washington DC"
        },
        {
            "q":"what is the capital of UK",
            "options":["A)London","B)Manchester","C)Birmingham","D)Liverpool"],
            "answer":"A)London"
        },
        {
            "q":"what is the capital of Australia",
            "options":["A)Sydney","B)Melbourne","C)Canberra","D)Brisbane"],
            "answer":"C)Canberra"
        },
        {
            "q":"what is the capital of Canada",
            "options":["A)Toronto","B)Vancouver","C)Ottawa","D)Montreal"],
            "answer":"C)Ottawa"
        }
    ]

    for i,q in enumerate(questions):
        print(f"Q{i+1}:{q["q"]}")
        for option in q["options"]:
            print(option)

        user_ans = input("Choose the correct option (A/B/C/D): ")
        if user_ans.strip().upper() == q["answer"][0]:
                print("Correct Answer!\n")
                score += 1
        else:
                print("Wrong Answer!\n")

    print(f"Your final score is {score} out of {len(questions)}")

run_quiz()    