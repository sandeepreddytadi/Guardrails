# debug.py - Debug script to identify issues
import os
from dotenv import load_dotenv

def debug_setup():
    print("🔍 Debug Information:")
    print("=" * 40)
    
    # Check environment
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    print(f"API Key present: {'✅' if api_key else '❌'}")
    if api_key:
        print(f"API Key starts with: {api_key[:10]}...")
    
    # Check installations
    try:
        import nemoguardrails
        print(f"✅ nemoguardrails: {nemoguardrails.__version__}")
    except ImportError as e:
        print(f"❌ nemoguardrails: {e}")
    
    try:
        import google.generativeai
        print("✅ google-generativeai: installed")
    except ImportError as e:
        print(f"❌ google-generativeai: {e}")
    
    # Check files
    files_to_check = [
        ".env",
        "config/config.yml", 
        "config/rails.co"
    ]
    
    for file_path in files_to_check:
        if os.path.exists(file_path):
            print(f"✅ {file_path}: exists")
        else:
            print(f"❌ {file_path}: missing")
    
    print("\n🔧 Recommended actions:")
    if not api_key:
        print("1. Create .env file with GOOGLE_API_KEY=your_key")
    print("2. Run: pip install nemoguardrails google-generativeai python-dotenv")
    print("3. Try running: python test_simple.py")

if __name__ == "__main__":
    debug_setup()