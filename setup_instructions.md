"""
# Financial Chatbot with Nemo Guardrails Setup

## Prerequisites
- Python 3.8+
- Gemini API key from Google AI Studio

## Installation Steps

1. Create project directory:
   mkdir financial_chatbot
   cd financial_chatbot

2. Create virtual environment:
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies:
   pip install nemoguardrails google-generativeai python-dotenv pyyaml

4. Create directory structure:
   mkdir config

5. Create the following files with the content provided above:
   - main.py
   - test_bot.py
   - requirements.txt
   - .env (add your Gemini API key)
   - config/config.yml
   - config/rails.co
   - config/actions.py

6. Set up environment:
   - Get your Gemini API key from https://makersuite.google.com/app/apikey
   - Add your Gemini API key to .env file: GOOGLE_API_KEY=your_key_here
   - Make sure all files are in correct directories

## Running the Bot

### Interactive Mode:
python main.py

### Test Mode:
python test_bot.py

## Project Structure:
financial_chatbot/
├── main.py
├── test_bot.py
├── requirements.txt
├── .env
└── config/
    ├── config.yml
    ├── rails.co
    └── actions.py

## Features Included:
- Input validation for harmful/inappropriate requests
- Output filtering for compliance with financial advice regulations
- Off-topic request handling
- Automatic disclaimer addition
- Custom actions for financial calculations
- Comprehensive testing suite

The bot will refuse inappropriate requests, redirect off-topic questions,
and automatically add disclaimers to investment-related responses.
"""