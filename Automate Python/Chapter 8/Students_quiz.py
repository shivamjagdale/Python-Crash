# You want to give everyone a quiz about the capitals of the 
# 50 US states.
# But there's one problem: you don't want students to copy 
# answers from each other.
# Instead of creating one quiz and giving everyone the same 
# questions in the same order, Python automatically creates 
# 35 different quizzes and with questions mix-matched. 

# We provide 4 multiple-choice answers and we also create 
# 35 question text files and 35 answer key files.

import random

# store the states and their capital

capitals = {'Alabama': 'Montgomery',
    'Alaska': 'Juneau',
    'Arizona': 'Phoenix',
    'Arkansas': 'Little Rock',
    'California': 'Sacramento',
    'Colorado': 'Denver',
    'Connecticut': 'Hartford',
    'Delaware': 'Dover',
    'Florida': 'Tallahassee',
    'Georgia': 'Atlanta',
    'Hawaii': 'Honolulu',
    'Idaho': 'Boise',
    'Illinois': 'Springfield',
    'Indiana': 'Indianapolis',
    'Iowa': 'Des Moines',
    'Kansas': 'Topeka',
    'Kentucky': 'Frankfort',
    'Louisiana': 'Baton Rouge',
    'Maine': 'Augusta',
    'Maryland': 'Annapolis',
    'Massachusetts': 'Boston',
    'Michigan': 'Lansing',
    'Minnesota': 'Saint Paul',
    'Mississippi': 'Jackson',
    'Missouri': 'Jefferson City',
    'Montana': 'Helena',
    'Nebraska': 'Lincoln',
    'Nevada': 'Carson City',
    'New Hampshire': 'Concord',
    'New Jersey': 'Trenton',
    'New Mexico': 'Santa Fe',
    'New York': 'Albany',
    'North Carolina': 'Raleigh',
    'North Dakota': 'Bismarck',
    'Ohio': 'Columbus',
    'Oklahoma': 'Oklahoma City',
    'Oregon': 'Salem',
    'Pennsylvania': 'Harrisburg',
    'Rhode Island': 'Providence',
    'South Carolina': 'Columbia',
    'South Dakota': 'Pierre',
    'Tennessee': 'Nashville',
    'Texas': 'Austin',
    'Utah': 'Salt Lake City',
    'Vermont': 'Montpelier',
    'Virginia': 'Richmond',
    'Washington': 'Olympia',
    'West Virginia': 'Charleston',
    'Wisconsin': 'Madison',
    'Wyoming': 'Cheyenne'
}

# Generate 35 quiz files 

for quizNum in range(35):
    quiz_file = open("C:\\Users\\Shivam\\Downloads\\capitalquiz%s.txt" % (quizNum + 1), "w")
    answer_key = open("C:\\Users\\Shivam\\Downloads\\answer_key%s.txt" % (quizNum+1), "w")

    # Write a header for quiz and # Quiz title
    quiz_file.write("Name:\n\nDate:\n\nPeriod:\n\n")
    
    quiz_file.write((" "*20) + "State Capitals Quiz (Form %s)" % (quizNum+1))
    quiz_file.write("\n\n")

    # shuffle the order of the states 
    states = list(capitals.keys())
    random.shuffle(states)

    # Loop thru all 50 states making a question for each
    for question in range(50):
        correct_answers = capitals[states[question]] # Illionis capital["Illionis"]=springfield
        wrong_answers = list(capitals.values())

        # remove correct answer from the wrong answers 
        del wrong_answers[wrong_answers.index(correct_answers)]

        # Randomly select 3 wrong answers to display
        wrong_answers = random.sample(wrong_answers,3)

        # combine correct and wrong answers 
        answer_options = wrong_answers + [correct_answers]
        # randomize the 4 answer options
        random.shuffle(answer_options)

        # ---------------------------------------------

        # write the question into quiz file 
        quiz_file.write("%s. What is the Capital of %s?\n" %(question+1, states[question]))

        # Now the 4 answer choices
        for i in range(4):
            quiz_file.write("    %s. %s\n" % ("ABCD"[i], answer_options[i]))
        quiz_file.write("\n")

        # write the correct answer for each question into a separate answer-key file.
        answer_key.write("%s. %s\n" % (question+1, "ABCD"[answer_options.index(correct_answers)]))
    quiz_file.close()
    answer_key.close()