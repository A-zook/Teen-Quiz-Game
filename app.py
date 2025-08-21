#!/usr/bin/env python3
"""
🎯 Interactive Python Quiz Game for Teens - Web Version
A beautiful web-based educational quiz about coding, AI tools, cloud computing, and technology!

This Flask web application allows teens to:
- Register and login with usernames/passwords
- Take a 15-question multiple choice quiz
- Track their scores and compete on a leaderboard
- Learn about coding and technology in a fun, visual way!

Just run: python app.py
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import json
import random
import os
import hashlib
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'quiz_game_secret_key_2024_development')

# File to store user data and scores
USER_DATA_FILE = "users.json"

# Quiz questions database - 15 questions about coding, AI, cloud, and bootcamp topics
QUIZ_QUESTIONS = [
    {
        "question": "What does HTML stand for?",
        "options": ["Hypertext Markup Language", "High Tech Modern Language", 
                   "Home Tool Markup Language", "Hyperlink and Text Markup Language"],
        "correct": 0,
        "explanation": "HTML stands for Hypertext Markup Language - it's the standard language for creating web pages!"
    },
    {
        "question": "Which programming language is known as the 'language of the web' for frontend development?",
        "options": ["Python", "JavaScript", "Java", "C++"],
        "correct": 1,
        "explanation": "JavaScript runs in web browsers and makes websites interactive and dynamic!"
    },
    {
        "question": "What does API stand for?",
        "options": ["Application Programming Interface", "Automated Program Integration", 
                   "Advanced Programming Instructions", "Application Process Integration"],
        "correct": 0,
        "explanation": "APIs let different software applications talk to each other - like ordering food through an app!"
    },
    {
        "question": "Which of these is a popular AI chatbot?",
        "options": ["GitHub", "ChatGPT", "Visual Studio Code", "Stack Overflow"],
        "correct": 1,
        "explanation": "ChatGPT is an AI assistant that can help with coding, writing, and answering questions!"
    },
    {
        "question": "What does CSS stand for?",
        "options": ["Computer Style Sheets", "Creative Style System", 
                   "Cascading Style Sheets", "Code Style Syntax"],
        "correct": 2,
        "explanation": "CSS makes websites look beautiful by controlling colors, fonts, layouts, and animations!"
    },
    {
        "question": "Which cloud service is provided by Amazon?",
        "options": ["Google Cloud Platform", "Microsoft Azure", "AWS", "DigitalOcean"],
        "correct": 2,
        "explanation": "AWS (Amazon Web Services) is one of the biggest cloud platforms in the world!"
    },
    {
        "question": "What is Git used for?",
        "options": ["Creating websites", "Version control", "Database management", "Image editing"],
        "correct": 1,
        "explanation": "Git helps developers track changes in their code and collaborate with others safely!"
    },
    {
        "question": "Which of these is NOT a programming language?",
        "options": ["Python", "JavaScript", "Photoshop", "Java"],
        "correct": 2,
        "explanation": "Photoshop is image editing software, not a programming language!"
    },
    {
        "question": "What does the term 'debugging' mean in programming?",
        "options": ["Adding new features", "Writing documentation", 
                   "Finding and fixing errors", "Testing the user interface"],
        "correct": 2,
        "explanation": "Debugging is like being a detective - you find and fix the bugs (errors) in your code!"
    },
    {
        "question": "Which AI tool can help you write code?",
        "options": ["Spotify", "GitHub Copilot", "Netflix", "Instagram"],
        "correct": 1,
        "explanation": "GitHub Copilot is like having an AI coding buddy that suggests code as you type!"
    },
    {
        "question": "What does 'responsive design' mean in web development?",
        "options": ["Fast loading websites", "Websites that work on different screen sizes", 
                   "Interactive animations", "Voice-controlled interfaces"],
        "correct": 1,
        "explanation": "Responsive design makes websites look great on phones, tablets, and computers!"
    },
    {
        "question": "Which of these is a popular code editor?",
        "options": ["Microsoft Word", "Visual Studio Code", "PowerPoint", "Excel"],
        "correct": 1,
        "explanation": "Visual Studio Code (VS Code) is a super popular, free code editor loved by developers!"
    },
    {
        "question": "What is machine learning?",
        "options": ["Teaching computers to learn patterns from data", "Building physical robots", 
                   "Creating video games", "Designing websites"],
        "correct": 0,
        "explanation": "Machine learning helps computers get smarter by learning from data - like how Netflix recommends movies!"
    },
    {
        "question": "What does 'open source' mean?",
        "options": ["Expensive software", "Code that anyone can view and modify", 
                   "Software only for companies", "Closed and secret code"],
        "correct": 1,
        "explanation": "Open source software is like sharing recipes - everyone can see, use, and improve the code!"
    },
    {
        "question": "Which of these is used to style web pages?",
        "options": ["HTML", "JavaScript", "CSS", "SQL"],
        "correct": 2,
        "explanation": "CSS is the artist of web development - it makes websites colorful and beautiful!"
    }
]

def create_user_file():
    """Create the users.json file if it doesn't exist"""
    if not os.path.exists(USER_DATA_FILE):
        initial_data = {"users": {}}
        with open(USER_DATA_FILE, 'w') as f:
            json.dump(initial_data, f, indent=2)

def load_user_data():
    """Load user data from JSON file"""
    create_user_file()
    try:
        with open(USER_DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {"users": {}}

def save_user_data(data):
    """Save user data to JSON file"""
    try:
        with open(USER_DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def hash_password(password):
    """Simple password hashing for basic security"""
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/')
def home():
    """Home page with login/register options"""
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    """Handle user registration"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'message': 'No data received'})
            
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password cannot be empty!'})
        
        if len(username) < 3:
            return jsonify({'success': False, 'message': 'Username must be at least 3 characters long!'})
            
        if len(password) < 3:
            return jsonify({'success': False, 'message': 'Password must be at least 3 characters long!'})
        
        # Load existing users
        user_data = load_user_data()
        
        # Check if user already exists
        if username in user_data["users"]:
            return jsonify({'success': False, 'message': f'Username "{username}" already exists! Try logging in instead.'})
        
        # Create new user
        user_data["users"][username] = {
            "password": hash_password(password),
            "scores": [],
            "highest_score": 0,
            "total_games": 0,
            "created_at": datetime.now().isoformat()
        }
        
        if save_user_data(user_data):
            session['username'] = username
            return jsonify({'success': True, 'message': f'Welcome to the quiz, {username}! Your account has been created!'})
        else:
            return jsonify({'success': False, 'message': 'Failed to create account. Please try again.'})
            
    except Exception as e:
        print(f"Registration error: {e}")
        return jsonify({'success': False, 'message': 'An error occurred during registration. Please try again.'})

@app.route('/login', methods=['POST'])
def login():
    """Handle user login"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'message': 'No data received'})
            
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password cannot be empty!'})
        
        # Load user data
        user_data = load_user_data()
        
        # Check if user exists and password is correct
        if username in user_data["users"]:
            stored_password = user_data["users"][username]["password"]
            if stored_password == hash_password(password):
                session['username'] = username
                return jsonify({'success': True, 'message': f'Welcome back, {username}! Ready for another quiz?'})
            else:
                return jsonify({'success': False, 'message': 'Incorrect password! Try again.'})
        else:
            return jsonify({'success': False, 'message': f'Username "{username}" not found! You might need to register first.'})
            
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'success': False, 'message': 'An error occurred during login. Please try again.'})

@app.route('/dashboard')
def dashboard():
    """Main dashboard for logged-in users"""
    if 'username' not in session:
        return redirect(url_for('home'))
    
    username = session['username']
    user_data = load_user_data()
    user_stats = user_data["users"].get(username, {})
    
    return render_template('dashboard.html', username=username, user_stats=user_stats)

@app.route('/quiz')
def quiz():
    """Quiz page"""
    if 'username' not in session:
        return redirect(url_for('home'))
    
    # Shuffle questions for variety
    shuffled_questions = QUIZ_QUESTIONS.copy()
    random.shuffle(shuffled_questions)
    
    # Store shuffled questions in session
    session['quiz_questions'] = shuffled_questions
    session['current_question'] = 0
    session['score'] = 0
    session['answers'] = []
    
    return render_template('quiz.html', username=session['username'])

@app.route('/get_question')
def get_question():
    """Get current question data"""
    if 'username' not in session or 'quiz_questions' not in session:
        return jsonify({'error': 'Session error'})
    
    current_q = session['current_question']
    questions = session['quiz_questions']
    
    if current_q >= len(questions):
        return jsonify({'finished': True})
    
    question = questions[current_q]
    return jsonify({
        'question_number': current_q + 1,
        'total_questions': len(questions),
        'question': question['question'],
        'options': question['options'],
        'finished': False
    })

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    """Submit answer and get feedback"""
    if 'username' not in session or 'quiz_questions' not in session:
        return jsonify({'error': 'Session error'})
    
    data = request.get_json()
    answer = data.get('answer')
    
    current_q = session['current_question']
    questions = session['quiz_questions']
    question = questions[current_q]
    
    is_correct = answer == question['correct']
    if is_correct:
        session['score'] += 1
    
    session['answers'].append({
        'question': question['question'],
        'selected': answer,
        'correct': question['correct'],
        'is_correct': is_correct
    })
    
    session['current_question'] += 1
    
    response = {
        'correct': is_correct,
        'explanation': question['explanation'],
        'score': session['score'],
        'question_number': current_q + 1,
        'total_questions': len(questions)
    }
    
    return jsonify(response)

@app.route('/quiz_complete')
def quiz_complete():
    """Show quiz completion page"""
    if 'username' not in session or 'score' not in session:
        return redirect(url_for('home'))
    
    username = session['username']
    score = session['score']
    total_questions = len(session.get('quiz_questions', []))
    percentage = (score / total_questions) * 100 if total_questions > 0 else 0
    
    # Save the score
    save_score(username, score)
    
    # Clean up session
    for key in ['quiz_questions', 'current_question', 'score', 'answers']:
        session.pop(key, None)
    
    return render_template('quiz_complete.html', 
                         username=username, 
                         score=score, 
                         total_questions=total_questions,
                         percentage=percentage)

def save_score(username, score):
    """Save the user's quiz score"""
    data = load_user_data()
    
    if username not in data["users"]:
        return False
    
    user = data["users"][username]
    user["scores"].append({
        "score": score,
        "date": datetime.now().isoformat()
    })
    user["total_games"] += 1
    
    # Update highest score if this is a new record
    if score > user["highest_score"]:
        user["highest_score"] = score
    
    return save_user_data(data)

@app.route('/leaderboard')
def leaderboard():
    """Show leaderboard page"""
    if 'username' not in session:
        return redirect(url_for('home'))
    
    data = load_user_data()
    
    # Create leaderboard data
    leaderboard_data = []
    for username, user_data in data["users"].items():
        if user_data["highest_score"] > 0:  # Only include users who have played
            avg_score = sum([s["score"] if isinstance(s, dict) else s for s in user_data["scores"]]) / len(user_data["scores"]) if user_data["scores"] else 0
            leaderboard_data.append({
                "username": username,
                "highest_score": user_data["highest_score"],
                "total_games": user_data["total_games"],
                "average_score": round(avg_score, 1)
            })
    
    # Sort by highest score (descending)
    leaderboard_data.sort(key=lambda x: x["highest_score"], reverse=True)
    
    return render_template('leaderboard.html', 
                         leaderboard=leaderboard_data[:10], 
                         username=session['username'])

@app.route('/statistics')
def statistics():
    """Show user statistics"""
    if 'username' not in session:
        return redirect(url_for('home'))
    
    username = session['username']
    data = load_user_data()
    user_stats = data["users"].get(username, {})
    
    # Calculate additional stats
    scores = user_stats.get("scores", [])
    if scores:
        score_values = [s["score"] if isinstance(s, dict) else s for s in scores]
        avg_score = sum(score_values) / len(score_values)
        latest_score = score_values[-1] if score_values else 0
    else:
        avg_score = 0
        latest_score = 0
    
    stats = {
        "total_games": user_stats.get("total_games", 0),
        "highest_score": user_stats.get("highest_score", 0),
        "average_score": round(avg_score, 1),
        "latest_score": latest_score,
        "scores": scores
    }
    
    return render_template('statistics.html', username=username, stats=stats)

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)