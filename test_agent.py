#!/usr/bin/env python3
"""Simple test script to verify the agent is working"""

from agent import agent, chat

# Test with a simple query
print("🤖 Testing AI Agent...")
print("=" * 50)

try:
    response = chat("What tools do you have available?")
    print("\n✅ Agent Response:")
    print(response)
    print("\n" + "=" * 50)
    print("✅ Agent is working!")
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()

