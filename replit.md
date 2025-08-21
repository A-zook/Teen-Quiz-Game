# Overview

This is an interactive Python quiz game designed specifically for teenagers to learn about coding, AI tools, cloud computing, and technology. The application provides a fun educational experience where users can register accounts, take multiple-choice quizzes, track their scores, and compete on leaderboards. The quiz contains 15 questions covering various technology topics and includes features like user authentication, score tracking, and a beautiful web interface for an engaging user experience.

The project now features both console-based and web-based interfaces, with the web version providing enhanced visual appeal through modern UI components, animations, and responsive design.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Application Structure
The application now supports two interfaces:

1. **Console Version** (`quiz.py`): Original terminal-based interface with colorful output using colorama
2. **Web Version** (`app.py`): Modern Flask web application with beautiful HTML/CSS/JavaScript interface

The web version was added to provide enhanced user experience with visual buttons, modern design, responsive layout, and improved accessibility for teens who prefer graphical interfaces over command-line tools.

## Data Storage
The system uses a simple JSON file-based storage approach (`users.json`) for persisting user data, including usernames, hashed passwords, and quiz scores. This lightweight solution was selected to avoid database setup complexity while still providing data persistence between sessions.

## Authentication System
User authentication is implemented using SHA-256 password hashing for basic security. The system stores hashed passwords rather than plain text, providing a fundamental security layer while keeping implementation simple for educational purposes.

## Quiz Engine
The quiz system uses a predefined question bank stored as a Python data structure within the code. Questions are presented with multiple-choice options, immediate feedback, and explanations. This approach allows for easy modification of quiz content without external file dependencies.

## User Interface
The application now offers two interfaces:

### Console Interface
- Command-line interface enhanced with colorama for terminal colors and styling
- Colorful output creates an engaging experience while maintaining broad compatibility
- Graceful fallback provided when colorama is not available

### Web Interface
- Modern Flask web application with responsive HTML/CSS/JavaScript
- Beautiful gradient backgrounds, smooth animations, and modern UI components
- Mobile-friendly responsive design that works on phones, tablets, and computers
- Interactive elements with hover effects, button animations, and visual feedback
- Progress bars, score displays, and achievement celebrations
- Modal dialogs for feedback and confirmations

## Score Management
User scores are tracked and stored persistently, with a leaderboard system that encourages competition among users. Scores are associated with user accounts and maintained across sessions.

# External Dependencies

## Required Python Packages
- **flask**: Web framework for the modern web interface, providing routing, templating, and session management
- **colorama**: Provides cross-platform colored terminal output for the console version. Includes graceful fallback functionality

## Standard Library Dependencies
- **json**: Used for reading and writing user data to persistent storage
- **random**: Provides question shuffling and randomization features
- **os**: File system operations for data persistence
- **hashlib**: SHA-256 password hashing for basic security
- **datetime**: Timestamp tracking for user statistics and score history
- **sys**: System-specific parameters and functions (console version)

## Web Assets
- **Font Awesome**: Icon library for modern UI elements (loaded from CDN)
- **Google Fonts (Poppins)**: Modern typography for the web interface (loaded from CDN)
- **Custom CSS**: Responsive design with animations and modern styling
- **Custom JavaScript**: Interactive features, form validation, and user experience enhancements

## File Dependencies
- **users.json**: JSON file storing user accounts, passwords, and scores with timestamps
- **templates/**: HTML templates for the web interface
- **static/**: CSS and JavaScript assets for styling and interactivity

The application supports both console and web modes, making it accessible to users who prefer either interface while maintaining the same core functionality and data storage.