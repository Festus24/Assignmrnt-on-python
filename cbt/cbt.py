cbt_exam = {
    1:{"Question": "Kola is a guy name", "Option":["A. Yes", "B. No", "C. All of the above"], "Answer": "A"},
    2:{"Question": "The principal and the mathematics teacher __________ here ", "Option":["A. is", "B. are", "c. they"], "Answer": "B"},
    3:{"Question": "Okoro study at __________  school", "Option":["A. SQI", "B. Poolot", "C. Cephas"], "Answer": "A"},
    4:{"Question": "The poor ________ help", "Option":["A. Needed", "B. Needs", "C. Need"], "Answer": "C"},
    5:{"Question": "Choose the odd among this", "Option":["A. Lion", "B. Goat", "C. Elephant"], "Answer": "B"},
    6:{"Question": "Fola ______ a pen now", "Option":["A. Has", "B. As", "c. Have"], "Answer": "A"},
    7:{"Question": "The principal _______ his face", "Option":["A. hide", "B. hides", "C. Hid"], "Answer": "B"},
    8:{"Question": "The following are Proteins except", "Option":["A. Egg", "B. Beans", "C. Amala"], "Answer": "C"},
    9:{"Question": "The following are Carbohydrate except", "Option":["A. Amala", "B. Pounded Yam", "C. Egg"], "Answer": "C"},
    10:{"Question": "Pick the correct option", "Option":["A. Carbonhydrate", "B. Cabohydrate", "C. Carbohydrate"], "Answer": "C"},
}
score = 0

for single_question, question in cbt_exam.items():
    print(f"{single_question}. {question["Question"]}")
    
    for answer in question["Option"]:
        print(answer)
    
    user_input = input("Select your option: ").capitalize()
    
    if user_input == question["Answer"]:
        print("correct")
        score+=10
        
    else:
        print("incorrect")
print(f"Total score: {score}")


