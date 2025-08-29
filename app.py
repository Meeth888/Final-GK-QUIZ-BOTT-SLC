# Import necessary modules from the Flask framework
from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

# A dictionary to store the quiz questions, answers, and choices
# This makes it easy to add more questions later
# The key is the topic, and the value is a list of question dictionaries
QUIZ_DATA = {
    "Science": [
        {
            "question": "Which planet is known as the 'Red Planet'?",
            "options": ["Mars", "Jupiter", "Venus"],
            "answer": "Mars"
        },
        {
            "question": "What gas do plants absorb from the atmosphere?",
            "options": ["Oxygen", "Carbon Dioxide", "Nitrogen"],
            "answer": "Carbon Dioxide"
        },
        {
            "question": "What is the smallest unit of life?",
            "options": ["Molecule", "Atom", "Cell"],
            "answer": "Cell"
        }
    ],
    "History": [
        {
            "question": "Who was the first President of the United States?",
            "options": ["Abraham Lincoln", "George Washington", "Thomas Jefferson"],
            "answer": "George Washington"
        },
        {
            "question": "In what year did the Titanic sink?",
            "options": ["1912", "1905", "1923"],
            "answer": "1912"
        },
        {
            "question": "Who invented the light bulb?",
            "options": ["Nikola Tesla", "Thomas Edison", "Albert Einstein"],
            "answer": "Thomas Edison"
        }
    ],
    "Sports": [
        {
            "question": "Which sport is known as the 'king of sports'?",
            "options": ["Basketball", "Football", "Soccer"],
            "answer": "Soccer"
        },
        {
            "question": "How many players are on a baseball team?",
            "options": ["9", "11", "7"],
            "answer": "9"
        },
        {
            "question": "What is the largest sports stadium in the world?",
            "options": ["AT&T Stadium", "Rungrado 1st of May Stadium", "Wembley Stadium"],
            "answer": "Rungrado 1st of May Stadium"
        }
    ]
}

# Define the feedback messages based on the score
# This provides the motivational feedback requested
FEEDBACK = {
    0: "Don't give up, you'll do better next time 💪",
    1: "Good try, keep learning 📚",
    2: "Good job, you're on the right track! ✨",
    3: "Excellent! You're a future genius 🌟"
}

# Define the route for the main page of the application
@app.route('/', methods=['GET', 'POST'])
def index():
    # If a POST request is received (when a topic button is clicked)
    if request.method == 'POST':
        # Get the chosen topic from the form data
        topic = request.form.get('topic')
        # Redirect the user to the quiz page for that topic
        # The quiz page is handled by the same route, but the Jinja template will change
        return render_template('index.html', topic=topic, questions=QUIZ_DATA.get(topic))
    
    # If it's a GET request, just show the main page with topic selection
    return render_template('index.html')

# Define the route for submitting the quiz answers
@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    # Get the topic from the hidden form field
    topic = request.form.get('topic')
    # Get the quiz questions for the selected topic
    questions = QUIZ_DATA.get(topic)
    score = 0

    # Loop through each question to check the answer and calculate the score
    for i, question_data in enumerate(questions):
        # Get the user's answer from the form using a unique key for each question
        user_answer = request.form.get(f"question_{i}")
        # Compare the user's answer to the correct answer
        if user_answer == question_data['answer']:
            score += 1
    
    # Get the feedback message based on the calculated score
    feedback_message = FEEDBACK.get(score)

    # Render the result page, passing the score and feedback message to the template
    return render_template('result.html', score=score, total_questions=len(questions), feedback=feedback_message)

# Run the Flask app in debug mode
if __name__ == '__main__':
    app.run(debug=True)
