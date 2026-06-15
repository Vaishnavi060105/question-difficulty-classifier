from classifier import classify_question

questions = [

    "What is Python?",

    "Explain DBMS architecture.",

    "Analyze Dijkstra Algorithm complexity."

]

for q in questions:

    print("Question:", q)

    print("Difficulty:", classify_question(q))

    print("-------------------")