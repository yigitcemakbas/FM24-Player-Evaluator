# FM24 Scout
![Python](https://img.shields.io/badge/python-3.x-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A comprehensive Python-based footballer evaluation tool that analyzes player attributes across multiple positions and generates professional scouting reports using AI.

## Features
- Multi-Position Analysis: Evaluates player suitability for all positions.
- Position Constraints: Applies realistic minimum requirements for each position.
- AI-Powered Scouting Reports: Generates detailed, honest scouting reports using Groq's LLaMA model (mainly for roleplay purposes)
- Easy-to-use CLI Navigation

# Prerequisites
- Python 3.7+
-  Groq API key

# Setup
1. Clone the repository:
  ```
  git clone https://github.com/yigitcemakbas/FM24-Player-Evaluator.git
  ```
  ```
  cd football-scout-system
  ```
2. Install required dependencies:
   ```
   pip install groq python-dotenv
   ```
# Creating Your API Key:
1. Go to https://groq.com/ and sign up. Once logged in, generate an API key from your account dashboard.
2. Create a .env file in the directory
3. Add your API key
   Inside the .env, add the following line (replace 'your_api_key' here with the API key you've generated.
   ```
   GROQ_API_KEY=your_api_key_here
   ```
# Usage
## Running The Application
```
python main.py
```
## Input Process
1. Select the position you want to scout the position for.
2. Input FM24 player attributes (1-20).
3. Use the navigation commands.

# Position-Specific Analysis
The system evaluates a player's fit for a position with a weighting system. The system does not take age, your team's structure/tactics, personality, or intangibles (professionalism, adaptability, etc.) into account. It only takes player attributes, applies weights, bonuses, and penalties, and returns a grading and a report. 

Please note that the weights, constraints, and bonuses are all fit for my standard of football. Therefore, I've tried to make it easy for anyone to adjust the code to their likings: all you need to do is go into the positions function and adjust the numbers under each position.

HOWEVER: the weights need to add up to 1 individually. For example: The weights (multipliers) you set for fb_technical_weights has to add up to 1, and so do the weights in fb_mental_weights, and so on.

This isn't the case for bonus multipliers, you may change them freely.

# Contributing
Feel free to contribute by:
- Adding new positions
- Improving the weighting algorithms
- Enhancing the AI prompts for better scouting reports
- Adding new features like player comparison

# License
This project is open source and available under the MIT License.

# API Usage
This project uses the Groq API for generating scouting reports. Make sure you have sufficient API credits and comply with Groq's usage policies.
