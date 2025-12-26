

question = ['Q1) What is the capital of France?',
            'Q2) What is 2 + 2?',
            'Q3) Who wrote "Romeo and Juliet"?',
            'Q4) What is the largest planet in our solar system?',
            'Q5) Who painted the Mona Lisa?',
            'Q6) What is the boiling point of water?',
            'Q7) Who discovered penicillin?',
            'Q8) What is the chemical symbol for gold?',
            'Q9) Who was the first President of the United States?',
            'Q10) What is the hardest natural substance on Earth?']

options = ['A) Paris B) London C) Berlin D) Madrid', 
          'A) 3 B) 4 C) 5 D) 6', 
          'A) Dickens B) Hemingway C) Shakespeare D) Tolkien', 
          'A) Saturn B) Earth C) Mars D) Jupiter',
          'A) Da Vinci B) Van Gogh C) Picasso D) Rembrandt', 
          'A) 90°C B) 100°C C) 80°C D) 70°C', 
          'A) Newton B) Einstein C) Fleming D) Curie', 
          'A) Ag B) Fe C) Pb D) Au',
          'A) Washington B) Lincoln C) Jefferson D) Adams', 
          'A) Gold B) Diamond C) Silver D) Iron']

answers = ['A', 'B', 'C', 'D', 'A', 'B', 'C', 'D', 'A', 'B']

Amount = [1000, 2000, 5000, 10000, 50000, 100000, 200000, 500000, 900000, 1000000]

    
print('''    
                                WELCOME TO KBC
                              Kaun Banega Corepati\n 
''')
reward = []
for i in range(10):
    print(question[i],'for ₹',Amount[i],'\n')
    print(options[i],'\n')
    user_input = input('Enter your answer (A, B, C, or D): ').upper()
    
    if user_input not in ['A', 'B', 'C', 'D']:
        print("Invalid input. Please enter A, B, C, or D.\n")
        user_input = input('Enter your answer (A, B, C, or D): ').upper()
        print("Invalid input. Please enter A, B, C, or D.\n")
        user_input = input('Enter your answer (A, B, C, or D): ').upper()
        print("Invalid input. Please enter A, B, C, or D.\n")
        continue
    
    if user_input == answers[i]:
        print("Correct answer!\n")
        print('You have won','₹',Amount[i],'\n')
        reward = Amount[:i+1] 
        print('Your total amount is:', sum(reward),'\n')
        print('Here`s your next question:\n')
    else:
        print(f"Wrong answer! The correct answer was {answers[i]}.\n")
        # print(f"You loose!\n your total winning is {sum(reward)}")
        break

print("Thank you for playing KBC!")
print(f"Your total winnings is:₹{sum(reward)}")
