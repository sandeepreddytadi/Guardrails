# test_simple.py - Simple test without complex config
import asyncio
import os
import gemini_provider
from dotenv import load_dotenv

load_dotenv()

async def test_basic():
    try:
        import google.generativeai as genai
        
        # Test basic Gemini connection first
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("❌ No API key found")
            return
            
        print("🔄 Testing basic Gemini connection...")
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Hello, can you help with financial questions?")
        
        print("✅ Basic Gemini connection works!")
        print(f"Response: {response.text}")
        
        # Now test with Nemo Guardrails
        print("\n🔄 Testing with Nemo Guardrails...")
        from nemoguardrails import LLMRails, RailsConfig
        
        # Minimal working config
        config = RailsConfig.from_content(
            colang_content="# Minimal config",
            yaml_content=f"""
            models:
              - type: main
                engine: google  
                model: gemini-1.5-flash
            """
        )
        
        app = LLMRails(config)
        
        test_messages = [
            "Hello, can you help with finance?",
            "What is compound interest?",
            "How do I budget my money?"
        ]
        
        for msg in test_messages:
            print(f"\n👤 User: {msg}")
            try:
                response = await app.generate_async(messages=[{
                    "role": "user",
                    "content": msg
                }])
                print(f"🤖 Bot: {response['content']}")
            except Exception as e:
                print(f"❌ Error: {e}")
        
        print("\n✅ Test completed!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_basic())
