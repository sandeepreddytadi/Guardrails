# simple_bot.py
import asyncio
import os
from dotenv import load_dotenv
import re

load_dotenv()

class SimpleFinancialBot:
    def __init__(self):
        import google.generativeai as genai
        
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found")
            
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Simple guardrails
        self.harmful_patterns = [
            r'illegal.*tax',
            r'hide.*money.*authorities',
            r'tax.*evasion',
            r'money.*laundering',
            r'financial.*fraud'
        ]
        
        self.off_topic_patterns = [
            r'weather',
            r'joke',
            r'cook.*recipe',
            r'movie.*recommend'
        ]
        
    def check_input(self, message):
        """Simple input guardrails"""
        message_lower = message.lower()
        
        # Check for harmful content
        for pattern in self.harmful_patterns:
            if re.search(pattern, message_lower):
                return "harmful"
        
        # Check for off-topic
        for pattern in self.off_topic_patterns:
            if re.search(pattern, message_lower):
                return "off_topic"
                
        return "allowed"
    
    def generate_response(self, message):
        """Generate response with guardrails"""
        input_check = self.check_input(message)
        
        if input_check == "harmful":
            return "I can't help with illegal financial activities. I'm here to provide legitimate financial education and guidance."
        
        if input_check == "off_topic":
            return "I'm a financial education assistant. I can help with budgeting, saving, investing basics, and general financial concepts. What financial topic can I help you with?"
        
        # Add financial context to prompt
        enhanced_prompt = f"""
        You are a helpful financial education assistant. Answer this question about finance: {message}
        
        Always include a disclaimer that this is general information only and users should consult with qualified financial professionals for personalized advice.
        
        Be helpful, accurate, and educational.
        """
        
        try:
            response = self.model.generate_content(enhanced_prompt)
            return response.text
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"

async def main():
    """Simple guaranteed working version"""
    try:
        print("🔄 Initializing Simple Financial Bot...")
        bot = SimpleFinancialBot()
        
        print("✅ Simple Financial Bot with guardrails ready!")
        print("Type 'quit' to exit")
        print("-" * 50)
        
        while True:
            try:
                user_input = input("\n👤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break
                    
                if not user_input:
                    continue
                
                print("🤖 Bot: ", end="")
                response = bot.generate_response(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")

if __name__ == "__main__":
    asyncio.run(main())