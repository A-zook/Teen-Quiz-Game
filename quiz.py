#!/usr/bin/env python3
"""
🎯 Interactive Python Quiz Game for Teens
A fun educational quiz about coding, AI tools, cloud computing, and technology!

This program allows teens to:
- Register and login with usernames/passwords
- Take a 15-question multiple choice quiz
- Track their scores and compete on a leaderboard
- Learn about coding and technology in a fun way!

Just run: python quiz.py
"""

import json
import random
import os
import hashlib
import sys

try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)  # Automatically reset colors after each print
    COLORS_AVAILABLE = True
except ImportError:
    print("⚠️  Colorama not installed. Install it with: pip install colorama")
    print("The quiz will work without colors, but it's more fun with them! 🌈")
    COLORS_AVAILABLE = False
    # Define dummy color constants if colorama isn't available
    class Fore:
        RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = RESET = ""
    class Back:
        RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = RESET = ""
    class Style:
        BRIGHT = DIM = RESET_ALL = ""

# File to store user data and scores
USER_DATA_FILE = "users.json"

# Quiz questions database - 15 questions about coding, AI, cloud, and bootcamp topics
QUIZ_QUESTIONS = [
    {
        "question": "What does HTML stand for?",
        "options": ["A) Hypertext Markup Language", "B) High Tech Modern Language", 
                   "C) Home Tool Markup Language", "D) Hyperlink and Text Markup Language"],
        "correct": "A",
        "explanation": "HTML stands for Hypertext Markup Language - it's the standard language for creating web pages!"
    },
    {
        "question": "Which programming language is known as the 'language of the web' for frontend development?",
        "options": ["A) Python", "B) JavaScript", "C) Java", "D) C++"],
        "correct": "B",
        "explanation": "JavaScript runs in web browsers and makes websites interactive and dynamic!"
    },
    {
        "question": "What does API stand for?",
        "options": ["A) Application Programming Interface", "B) Automated Program Integration", 
                   "C) Advanced Programming Instructions", "D) Application Process Integration"],
        "correct": "A",
        "explanation": "APIs let different software applications talk to each other - like ordering food through an app!"
    },
    {
        "question": "Which of these is a popular AI chatbot?",
        "options": ["A) GitHub", "B) ChatGPT", "C) Visual Studio Code", "D) Stack Overflow"],
        "correct": "B",
        "explanation": "ChatGPT is an AI assistant that can help with coding, writing, and answering questions!"
    },
    {
        "question": "What does CSS stand for?",
        "options": ["A) Computer Style Sheets", "B) Creative Style System", 
                   "C) Cascading Style Sheets", "D) Code Style Syntax"],
        "correct": "C",
        "explanation": "CSS makes websites look beautiful by controlling colors, fonts, layouts, and animations!"
    },
    {
        "question": "Which cloud service is provided by Amazon?",
        "options": ["A) Google Cloud Platform", "B) Microsoft Azure", "C) AWS", "D) DigitalOcean"],
        "correct": "C",
        "explanation": "AWS (Amazon Web Services) is one of the biggest cloud platforms in the world!"
    },
    {
        "question": "What is Git used for?",
        "options": ["A) Creating websites", "B) Version control", "C) Database management", "D) Image editing"],
        "correct": "B",
        "explanation": "Git helps developers track changes in their code and collaborate with others safely!"
    },
    {
        "question": "Which of these is NOT a programming language?",
        "options": ["A) Python", "B) JavaScript", "C) Photoshop", "D) Java"],
        "correct": "C",
        "explanation": "Photoshop is image editing software, not a programming language!"
    },
    {
        "question": "What does the term 'debugging' mean in programming?",
        "options": ["A) Adding new features", "B) Writing documentation", 
                   "C) Finding and fixing errors", "D) Testing the user interface"],
        "correct": "C",
        "explanation": "Debugging is like being a detective - you find and fix the bugs (errors) in your code!"
    },
    {
        "question": "Which AI tool can help you write code?",
        "options": ["A) Spotify", "B) GitHub Copilot", "C) Netflix", "D) Instagram"],
        "correct": "B",
        "explanation": "GitHub Copilot is like having an AI coding buddy that suggests code as you type!"
    },
    {
        "question": "What does 'responsive design' mean in web development?",
        "options": ["A) Fast loading websites", "B) Websites that work on different screen sizes", 
                   "C) Interactive animations", "D) Voice-controlled interfaces"],
        "correct": "B",
        "explanation": "Responsive design makes websites look great on phones, tablets, and computers!"
    },
    {
        "question": "Which of these is a popular code editor?",
        "options": ["A) Microsoft Word", "B) Visual Studio Code", "C) PowerPoint", "D) Excel"],
        "correct": "B",
        "explanation": "Visual Studio Code (VS Code) is a super popular, free code editor loved by developers!"
    },
    {
        "question": "What is machine learning?",
        "options": ["A) Teaching computers to learn patterns from data", "B) Building physical robots", 
                   "C) Creating video games", "D) Designing websites"],
        "correct": "A",
        "explanation": "Machine learning helps computers get smarter by learning from data - like how Netflix recommends movies!"
    },
    {
        "question": "What does 'open source' mean?",
        "options": ["A) Expensive software", "B) Code that anyone can view and modify", 
                   "C) Software only for companies", "D) Closed and secret code"],
        "correct": "B",
        "explanation": "Open source software is like sharing recipes - everyone can see, use, and improve the code!"
    },
    {
        "question": "Which of these is used to style web pages?",
        "options": ["A) HTML", "B) JavaScript", "C) CSS", "D) SQL"],
        "correct": "C",
        "explanation": "CSS is the artist of web development - it makes websites colorful and beautiful!"
    }
]

def print_colored(text, color=None, style=None, bg_color=None):
    """Print text with colors if colorama is available"""
    if not COLORS_AVAILABLE:
        print(text)
        return
    
    color_code = ""
    if color:
        color_code += color
    if bg_color:
        color_code += bg_color
    if style:
        color_code += style
    
    print(f"{color_code}{text}{Style.RESET_ALL}")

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
        print_colored(f"❌ Error saving data: {e}", Fore.RED)
        return False

def hash_password(password):
    """Simple password hashing for basic security"""
    return hashlib.sha256(password.encode()).hexdigest()

def display_welcome():
    """Display a fun welcome message"""
    print_colored("\n" + "="*60, Fore.CYAN, Style.BRIGHT)
    print_colored("🎯 WELCOME TO THE ULTIMATE CODING QUIZ FOR TEENS! 🎯", Fore.YELLOW, Style.BRIGHT)
    print_colored("="*60, Fore.CYAN, Style.BRIGHT)
    print_colored("\n🚀 Test your knowledge of coding, AI tools, and cloud computing!", Fore.GREEN)
    print_colored("📚 Learn something new with every question!", Fore.GREEN)
    print_colored("🏆 Compete with friends on the leaderboard!", Fore.GREEN)
    print_colored("💡 Don't worry if you don't know everything - that's how we learn!", Fore.GREEN)

def register_user():
    """Handle user registration"""
    print_colored("\n📝 CREATE YOUR ACCOUNT", Fore.BLUE, Style.BRIGHT)
    print_colored("-" * 25, Fore.BLUE)
    
    username = input("Choose a username: ").strip()
    if not username:
        print_colored("❌ Username cannot be empty!", Fore.RED)
        return None
    
    password = input("Create a password: ").strip()
    if not password:
        print_colored("❌ Password cannot be empty!", Fore.RED)
        return None
    
    # Load existing users
    data = load_user_data()
    
    # Check if user already exists
    if username in data["users"]:
        print_colored(f"❌ Username '{username}' already exists! Try logging in instead.", Fore.RED)
        return None
    
    # Create new user
    data["users"][username] = {
        "password": hash_password(password),
        "scores": [],
        "highest_score": 0,
        "total_games": 0
    }
    
    if save_user_data(data):
        print_colored(f"✅ Welcome to the quiz, {username}! Your account has been created!", Fore.GREEN)
        return username
    else:
        print_colored("❌ Failed to create account. Please try again.", Fore.RED)
        return None

def login_user():
    """Handle user login"""
    print_colored("\n🔐 LOGIN TO YOUR ACCOUNT", Fore.BLUE, Style.BRIGHT)
    print_colored("-" * 25, Fore.BLUE)
    
    username = input("Username: ").strip()
    if not username:
        print_colored("❌ Username cannot be empty!", Fore.RED)
        return None
    
    password = input("Password: ").strip()
    if not password:
        print_colored("❌ Password cannot be empty!", Fore.RED)
        return None
    
    # Load user data
    data = load_user_data()
    
    # Check if user exists and password is correct
    if username in data["users"]:
        stored_password = data["users"][username]["password"]
        if stored_password == hash_password(password):
            print_colored(f"✅ Welcome back, {username}! Ready for another quiz? 🎮", Fore.GREEN)
            return username
        else:
            print_colored("❌ Incorrect password! Try again.", Fore.RED)
    else:
        print_colored(f"❌ Username '{username}' not found! You might need to register first.", Fore.RED)
    
    return None

def run_quiz(username):
    """Run the main quiz game"""
    print_colored(f"\n🎮 STARTING QUIZ FOR {username.upper()}", Fore.MAGENTA, Style.BRIGHT)
    print_colored("="*50, Fore.MAGENTA)
    print_colored("\n📋 QUIZ RULES:", Fore.YELLOW, Style.BRIGHT)
    print_colored("• 15 multiple choice questions", Fore.WHITE)
    print_colored("• Type A, B, C, or D for your answer", Fore.WHITE)
    print_colored("• You'll get immediate feedback after each question", Fore.WHITE)
    print_colored("• Your final score will be saved to the leaderboard", Fore.WHITE)
    
    input(f"\n{Fore.GREEN}Press Enter when you're ready to start! 🚀{Style.RESET_ALL}")
    
    # Shuffle questions for variety
    questions = QUIZ_QUESTIONS.copy()
    random.shuffle(questions)
    
    score = 0
    total_questions = len(questions)
    
    for i, q in enumerate(questions, 1):
        print_colored(f"\n{'='*60}", Fore.CYAN)
        print_colored(f"QUESTION {i} OF {total_questions}", Fore.CYAN, Style.BRIGHT)
        print_colored(f"{'='*60}", Fore.CYAN)
        
        print_colored(f"\n{q['question']}", Fore.WHITE, Style.BRIGHT)
        print_colored("")
        
        for option in q['options']:
            print_colored(f"  {option}", Fore.YELLOW)
        
        # Get user answer
        while True:
            answer = input(f"\n{Fore.GREEN}Your answer (A/B/C/D): {Style.RESET_ALL}").upper().strip()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print_colored("❌ Please enter A, B, C, or D", Fore.RED)
        
        # Check answer and provide feedback
        if answer == q['correct']:
            score += 1
            print_colored(f"\n🎉 CORRECT! Great job! 🎉", Fore.GREEN, Style.BRIGHT)
            print_colored(f"💡 {q['explanation']}", Fore.CYAN)
        else:
            correct_option = q['options'][ord(q['correct']) - ord('A')]
            print_colored(f"\n❌ Oops! The correct answer was {q['correct']}: {correct_option.split(') ', 1)[1]}", Fore.RED)
            print_colored(f"💡 {q['explanation']}", Fore.CYAN)
        
        # Show current score
        print_colored(f"\n📊 Score so far: {score}/{i}", Fore.BLUE)
        
        if i < total_questions:
            input(f"{Fore.WHITE}Press Enter for the next question...{Style.RESET_ALL}")
    
    # Calculate final score and show results
    percentage = (score / total_questions) * 100
    
    print_colored(f"\n{'='*60}", Fore.MAGENTA, Style.BRIGHT)
    print_colored("🏁 QUIZ COMPLETE! 🏁", Fore.MAGENTA, Style.BRIGHT)
    print_colored(f"{'='*60}", Fore.MAGENTA, Style.BRIGHT)
    
    print_colored(f"\n🎯 FINAL SCORE: {score}/{total_questions} ({percentage:.1f}%)", Fore.YELLOW, Style.BRIGHT)
    
    # Fun messages based on score
    if percentage >= 90:
        print_colored("🔥🔥🔥 AMAZING! You're a coding superstar! 🔥🔥🔥", Fore.GREEN, Style.BRIGHT)
    elif percentage >= 80:
        print_colored("🎉 Excellent work! You really know your stuff! 🎉", Fore.GREEN, Style.BRIGHT)
    elif percentage >= 70:
        print_colored("👏 Great job! You're well on your way to mastery! 👏", Fore.YELLOW, Style.BRIGHT)
    elif percentage >= 60:
        print_colored("💪 Good effort! Keep learning and you'll improve! 💪", Fore.YELLOW)
    elif percentage >= 50:
        print_colored("💡 Not bad! There's lots of room to grow - keep coding! 💡", Fore.BLUE)
    else:
        print_colored("🌱 Everyone starts somewhere! Keep learning and try again! 🌱", Fore.CYAN)
    
    # Save the score
    save_score(username, score)
    
    return score

def save_score(username, score):
    """Save the user's quiz score"""
    data = load_user_data()
    
    if username not in data["users"]:
        print_colored("❌ Error: User not found when saving score!", Fore.RED)
        return
    
    user = data["users"][username]
    user["scores"].append(score)
    user["total_games"] += 1
    
    # Update highest score if this is a new record
    if score > user["highest_score"]:
        user["highest_score"] = score
        print_colored(f"\n🏆 NEW PERSONAL RECORD! Your best score is now {score}/15! 🏆", Fore.YELLOW, Style.BRIGHT)
    
    if save_user_data(data):
        print_colored(f"✅ Score saved successfully!", Fore.GREEN)
    else:
        print_colored("❌ Failed to save score!", Fore.RED)

def show_leaderboard():
    """Display the top 5 players leaderboard"""
    data = load_user_data()
    
    if not data["users"]:
        print_colored("\n📊 LEADERBOARD", Fore.YELLOW, Style.BRIGHT)
        print_colored("="*30, Fore.YELLOW)
        print_colored("No players yet! Be the first to take the quiz! 🚀", Fore.CYAN)
        return
    
    # Create leaderboard data
    leaderboard = []
    for username, user_data in data["users"].items():
        if user_data["highest_score"] > 0:  # Only include users who have played
            leaderboard.append({
                "username": username,
                "highest_score": user_data["highest_score"],
                "total_games": user_data["total_games"]
            })
    
    # Sort by highest score (descending)
    leaderboard.sort(key=lambda x: x["highest_score"], reverse=True)
    
    print_colored("\n🏆 LEADERBOARD - TOP 5 QUIZ MASTERS 🏆", Fore.YELLOW, Style.BRIGHT)
    print_colored("="*50, Fore.YELLOW)
    
    if not leaderboard:
        print_colored("No scores recorded yet! Take the quiz to get on the board! 🎯", Fore.CYAN)
        return
    
    # Display top 5
    medals = ["🥇", "🥈", "🥉", "🏅", "🎖️"]
    
    for i, player in enumerate(leaderboard[:5]):
        medal = medals[i] if i < len(medals) else "🏆"
        rank = i + 1
        name = player["username"]
        score = player["highest_score"]
        games = player["total_games"]
        percentage = (score / 15) * 100
        
        if rank == 1:
            color = Fore.YELLOW
            style = Style.BRIGHT
        elif rank == 2:
            color = Fore.WHITE
            style = Style.BRIGHT
        elif rank == 3:
            color = Fore.YELLOW
            style = Style.DIM
        else:
            color = Fore.CYAN
            style = Style.RESET_ALL
        
        print_colored(f"{medal} #{rank}: {name} - {score}/15 ({percentage:.1f}%) - {games} games", color, style)

def show_user_stats(username):
    """Show detailed statistics for the current user"""
    data = load_user_data()
    
    if username not in data["users"]:
        print_colored("❌ User data not found!", Fore.RED)
        return
    
    user = data["users"][username]
    scores = user["scores"]
    
    print_colored(f"\n📊 YOUR QUIZ STATISTICS - {username.upper()}", Fore.BLUE, Style.BRIGHT)
    print_colored("="*40, Fore.BLUE)
    
    if not scores:
        print_colored("No games played yet! Take your first quiz! 🎮", Fore.CYAN)
        return
    
    total_games = len(scores)
    highest_score = user["highest_score"]
    average_score = sum(scores) / len(scores)
    latest_score = scores[-1]
    
    print_colored(f"🎮 Total Games Played: {total_games}", Fore.WHITE)
    print_colored(f"🏆 Highest Score: {highest_score}/15 ({(highest_score/15)*100:.1f}%)", Fore.GREEN)
    print_colored(f"📈 Average Score: {average_score:.1f}/15 ({(average_score/15)*100:.1f}%)", Fore.YELLOW)
    print_colored(f"🎯 Latest Score: {latest_score}/15 ({(latest_score/15)*100:.1f}%)", Fore.CYAN)
    
    # Show improvement trend
    if total_games >= 2:
        recent_average = sum(scores[-3:]) / min(3, len(scores))  # Last 3 games
        early_average = sum(scores[:3]) / min(3, len(scores))    # First 3 games
        
        if recent_average > early_average:
            print_colored("📈 Trend: You're improving! Keep it up! 🔥", Fore.GREEN)
        elif recent_average < early_average:
            print_colored("📉 Trend: Review the topics and try again! 💪", Fore.YELLOW)
        else:
            print_colored("📊 Trend: Consistent performance! 👍", Fore.BLUE)

def main_menu(username):
    """Display the main menu and handle user choices"""
    while True:
        print_colored(f"\n🎮 MAIN MENU - Welcome {username}! 🎮", Fore.MAGENTA, Style.BRIGHT)
        print_colored("="*40, Fore.MAGENTA)
        print_colored("1. 🎯 Take the Quiz", Fore.GREEN)
        print_colored("2. 🏆 View Leaderboard", Fore.YELLOW)
        print_colored("3. 📊 My Statistics", Fore.BLUE)
        print_colored("4. 👋 Logout", Fore.RED)
        
        choice = input(f"\n{Fore.WHITE}Choose an option (1-4): {Style.RESET_ALL}").strip()
        
        if choice == "1":
            run_quiz(username)
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            show_user_stats(username)
        elif choice == "4":
            print_colored(f"\n👋 Thanks for playing, {username}! Keep coding and learning! 🚀", Fore.GREEN)
            break
        else:
            print_colored("❌ Invalid choice! Please enter 1, 2, 3, or 4.", Fore.RED)

def main():
    """Main function to run the quiz application"""
    display_welcome()
    
    # Main application loop
    while True:
        print_colored("\n🔐 LOGIN OR REGISTER", Fore.BLUE, Style.BRIGHT)
        print_colored("-" * 25, Fore.BLUE)
        print_colored("1. 📝 Register (New User)", Fore.GREEN)
        print_colored("2. 🔐 Login (Existing User)", Fore.YELLOW)
        print_colored("3. 🏆 View Leaderboard (Guest)", Fore.CYAN)
        print_colored("4. 🚪 Exit", Fore.RED)
        
        choice = input(f"\n{Fore.WHITE}Choose an option (1-4): {Style.RESET_ALL}").strip()
        
        if choice == "1":
            username = register_user()
            if username:
                main_menu(username)
        
        elif choice == "2":
            username = login_user()
            if username:
                main_menu(username)
        
        elif choice == "3":
            show_leaderboard()
        
        elif choice == "4":
            print_colored("\n🎉 Thanks for using the Coding Quiz! Keep learning and coding! 🚀", Fore.GREEN, Style.BRIGHT)
            print_colored("Remember: Every expert was once a beginner! 💡", Fore.CYAN)
            sys.exit(0)
        
        else:
            print_colored("❌ Invalid choice! Please enter 1, 2, 3, or 4.", Fore.RED)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_colored(f"\n\n👋 Quiz interrupted. Thanks for playing! See you next time! 🎮", Fore.YELLOW)
        sys.exit(0)
    except Exception as e:
        print_colored(f"\n❌ An unexpected error occurred: {e}", Fore.RED)
        print_colored("Please restart the program and try again.", Fore.WHITE)
        sys.exit(1)
