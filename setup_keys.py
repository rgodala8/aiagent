#!/usr/bin/env python3
"""
Setup script to configure API keys for the AI agent
"""

import os

def setup_api_keys():
    """Interactive setup for API keys"""
    print("🔑 AI Agent API Key Setup\n")
    print("You'll need API keys from:")
    print("  1. OpenAI - https://platform.openai.com/api-keys")
    print("  2. Arcade - https://arcade.chat (for Gmail/Calendar integration)")
    print("  3. Vapi - https://vapi.ai (for voice calls)\n")
    
    # Get API keys
    openai_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
    arcade_key = input("Enter your Arcade API key (or press Enter to skip): ").strip()
    vapi_key = input("Enter your Vapi API key (or press Enter to skip): ").strip()
    
    # Create .env file content
    env_content = []
    if openai_key:
        env_content.append(f"OPENAI_API_KEY={openai_key}")
    else:
        env_content.append("OPENAI_API_KEY=your_openai_api_key_here")
    
    if arcade_key:
        env_content.append(f"ARCADE_API_KEY={arcade_key}")
    else:
        env_content.append("ARCADE_API_KEY=your_arcade_api_key_here")
    
    if vapi_key:
        env_content.append(f"VAPI_API_KEY={vapi_key}")
    else:
        env_content.append("VAPI_API_KEY=your_vapi_api_key_here")
    
    # Write to .env file
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    try:
        with open(env_path, "w") as f:
            f.write("\n".join(env_content) + "\n")
        print(f"\n✅ API keys saved to {env_path}")
        print("⚠️  Make sure .env is in your .gitignore to keep keys secure!")
    except Exception as e:
        print(f"\n❌ Error writing .env file: {e}")
        print("\nYou can manually create a .env file with:")
        print("\n".join(env_content))

if __name__ == "__main__":
    setup_api_keys()

