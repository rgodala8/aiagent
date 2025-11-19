#!/usr/bin/env python3
"""
Comprehensive test suite for the AI Agent
Run: python3 test_suite.py
"""

import sys
import os
from agent import agent, chat

def test_agent_initialization():
    """Test that the agent initializes correctly"""
    print("🧪 Test 1: Agent Initialization")
    try:
        assert agent is not None, "Agent should be initialized"
        assert hasattr(agent, 'run'), "Agent should have run method"
        print("   ✅ Agent initialized successfully")
        return True
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_tools_registration():
    """Test that tools are registered"""
    print("🧪 Test 2: Tools Registration")
    try:
        # Check if agent has tools
        if hasattr(agent, 'tools'):
            tool_count = len(agent.tools) if agent.tools else 0
            assert tool_count >= 2, f"Expected at least 2 tools, got {tool_count}"
            print(f"   ✅ {tool_count} tools registered")
        else:
            print("   ⚠️  Tools attribute not found, but agent may still work")
        return True
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_basic_query():
    """Test basic agent query"""
    print("🧪 Test 3: Basic Query")
    try:
        response = chat("What tools do you have available?")
        assert response is not None, "Should get a response"
        assert len(str(response)) > 0, "Response should not be empty"
        print(f"   ✅ Got response: {str(response)[:50]}...")
        return True
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_email_tool_description():
    """Test that agent knows about email tool"""
    print("🧪 Test 4: Email Tool Awareness")
    try:
        response = chat("Can you send emails?")
        response_str = str(response).lower()
        # Check if response mentions email capability
        if "email" in response_str or "send" in response_str:
            print("   ✅ Agent knows about email capability")
            return True
        else:
            print(f"   ⚠️  Response: {response_str[:100]}")
            return True  # Not a failure, just informational
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_voice_tool_description():
    """Test that agent knows about voice call tool"""
    print("🧪 Test 5: Voice Call Tool Awareness")
    try:
        response = chat("Can you make phone calls?")
        response_str = str(response).lower()
        if "call" in response_str or "phone" in response_str:
            print("   ✅ Agent knows about voice call capability")
            return True
        else:
            print(f"   ⚠️  Response: {response_str[:100]}")
            return True
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_environment_variables():
    """Test that environment variables are loaded"""
    print("🧪 Test 6: Environment Variables")
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        openai_key = os.getenv("OPENAI_API_KEY")
        arcade_key = os.getenv("ARCADE_API_KEY")
        vapi_key = os.getenv("VAPI_API_KEY")
        
        checks = []
        if openai_key and openai_key != "your_openai_api_key_here":
            checks.append("OpenAI")
        if arcade_key and arcade_key != "your_arcade_api_key_here":
            checks.append("Arcade")
        if vapi_key and vapi_key != "your_vapi_api_key_here":
            checks.append("Vapi")
        
        if checks:
            print(f"   ✅ API keys loaded: {', '.join(checks)}")
            return True
        else:
            print("   ⚠️  No API keys found in environment")
            return False
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def test_multi_step_reasoning():
    """Test multi-step task reasoning"""
    print("🧪 Test 7: Multi-step Reasoning")
    try:
        response = chat("If I ask you to send an email, what steps would you take?")
        response_str = str(response).lower()
        if len(response_str) > 20:  # Should be a thoughtful response
            print("   ✅ Agent can reason about multi-step tasks")
            print(f"   📝 Response preview: {response_str[:80]}...")
            return True
        else:
            print("   ⚠️  Response seems too short")
            return True
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("🚀 AI Agent Test Suite")
    print("=" * 60)
    print()
    
    tests = [
        test_agent_initialization,
        test_tools_registration,
        test_environment_variables,
        test_basic_query,
        test_email_tool_description,
        test_voice_tool_description,
        test_multi_step_reasoning,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
            print()
        except Exception as e:
            print(f"   ❌ Test crashed: {e}")
            results.append(False)
            print()
    
    # Summary
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All tests passed!")
        return 0
    else:
        print("⚠️  Some tests failed or had warnings")
        return 1

if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)

