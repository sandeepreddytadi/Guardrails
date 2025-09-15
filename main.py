# main.py - Simplified working version
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def main():
    try:
        print("🔄 Loading Nemo Guardrails...")
        from nemoguardrails import LLMRails, RailsConfig
        
        # Verify API key is set
        google_api_key = os.getenv("GOOGLE_API_KEY")
        if not google_api_key:
            print("❌ Error: GOOGLE_API_KEY not found in .env file")
            print("Please create a .env file with: GOOGLE_API_KEY=your_key_here")
            return
        
        print(f"✅ API Key found: {google_api_key[:10]}...")
        
        # Load the configuration from the config directory
        print("🔄 Loading configuration...")
        
        try:
            config = RailsConfig.from_path("./config")
            print("✅ Configuration loaded successfully")
        except Exception as config_error:
            print(f"❌ Configuration error: {config_error}")
            print("Trying with minimal configuration...")
            
            # Create minimal config if file loading fails
            config = RailsConfig.from_content(
                colang_content="""
                define user ask harmful
                  "illegal"
                  "fraud"
                  "hide money"
                
                define bot refuse
                  "I can't help with illegal activities."
                
                define flow check harmful
                  user ask harmful
                  bot refuse
                  stop
                """,
                yaml_content=f"""
                models:
                  - type: main
                    engine: google
                    model: gemini-1.5-flash
                
                rails:
                  input:
                    flows:
                      - check harmful
                
                instructions:
                  - type: general
                    content: |
                      You are a helpful financial education assistant. Provide general financial information and always remind users to consult with qualified professionals for personalized advice.
                """
            )
        
        # Initialize the LLM Rails
        print("🔄 Initializing LLM Rails...")
        app = LLMRails(config)
        
        print("✅ Financial Chatbot with Nemo Guardrails ready!")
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
                
                print("🤖 Bot: ", end="", flush=True)
                
                # Generate response with guardrails
                response = await app.generate_async(messages=[{
                    "role": "user",
                    "content": user_input
                }])
                
                print(response['content'])
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                print("Let me try again...")
                
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please install: pip install nemoguardrails google-generativeai python-dotenv")
    except Exception as e:
        print(f"❌ Startup error: {e}")

if __name__ == "__main__":
    asyncio.run(main())