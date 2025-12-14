import random

print("Welcome to professor assistant version 1.0.")

# ask professor name
prof_name = input("Please Enter Your Name: ")

print(f"Hello Professor {prof_name}, I am here to help you create exams from a question bank.")

while True:

    create_exam = input("Do you want me to help you create an exam? (Yes to proceed | No to quit): ")

    if create_exam.lower() != "yes":
        print(f"Thank you professor {prof_name}. Have a good day!")
        break

    # get question bank file
    qbank_path = input("Please Enter the Path to the Question Bank: ")

    # read question bank file
    try:
        with open(qbank_path, "r") as f:
            lines = [line.strip() for line in f.readlines()]
    except:
        print("Could not open the question bank file. Check the path again.")
        continue

    # convert lines to (question, answer) pairs
    qa_pairs = []
    for i in range(0, len(lines), 2):
        if i + 1 < len(lines):
            question = lines[i]
            answer = lines[i + 1]
            qa_pairs.append((question, answer))

    if len(qa_pairs) == 0:
        print("The question bank does not contain valid question-answer pairs.")
        continue

    # number of Q&A to include
    try:
        count = int(input("How many question-answer pairs do you want to include in your exam? "))
    except:
        print("Enter a valid number.")
        continue

    # output file name
    save_file = input("Where do you want to save your exam? (e.g. midterm.txt): ")

    # randomly pick questions
    selected = []
    for _ in range(count):
        q, a = random.choice(qa_pairs)
        selected.append((q, a))

    # write the exam file
    try:
        with open(save_file, "w") as out:
            for idx, (q, a) in enumerate(selected, start=1):
                out.write(f"Q{idx}: {q}\n")
                out.write(f"A{idx}: {a}\n\n")

        print(f"Congratulations Professor {prof_name}. Your exam is created and saved in {save_file}.")

    except:
        print("Could not save the exam file. Try a different name or path.")