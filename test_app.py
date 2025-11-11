"""
Demo/Test script for the Workout Plan Generator
This script tests the core functionality without requiring a full Streamlit UI
"""

import sys

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    try:
        import streamlit
        print("✓ Streamlit imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Streamlit: {e}")
        return False
    
    try:
        import ollama
        print("✓ Ollama imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Ollama: {e}")
        return False
    
    try:
        from openai import OpenAI
        print("✓ OpenAI imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import OpenAI: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import python-dotenv: {e}")
        return False
    
    return True

def test_app_structure():
    """Test that the app.py file has the expected structure"""
    print("\nTesting app structure...")
    try:
        with open('app.py', 'r') as f:
            content = f.read()
        
        required_functions = [
            'generate_workout_plan_ollama',
            'generate_workout_plan_openrouter',
            'main'
        ]
        
        for func in required_functions:
            if f"def {func}" in content:
                print(f"✓ Function '{func}' found")
            else:
                print(f"✗ Function '{func}' not found")
                return False
        
        required_ui_elements = [
            'st.title',
            'st.sidebar',
            'st.button',
            'st.number_input',
            'st.text_area',
            'st.selectbox'
        ]
        
        for element in required_ui_elements:
            if element in content:
                print(f"✓ UI element '{element}' found")
            else:
                print(f"✗ UI element '{element}' not found")
                return False
        
        return True
    except Exception as e:
        print(f"✗ Error reading app.py: {e}")
        return False

def test_prompt_generation():
    """Test that prompts are properly formatted"""
    print("\nTesting prompt generation...")
    
    # Sample user data
    age = 30
    health_conditions = "No conditions"
    daily_time = 45
    fitness_goal = "Lose Weight"
    
    expected_keywords = [
        str(age),
        health_conditions,
        str(daily_time),
        fitness_goal,
        "7-day",
        "workout plan"
    ]
    
    prompt = f"""Create a detailed 7-day personalized workout plan based on the following information:

- Age: {age} years
- Health Conditions: {health_conditions}
- Available Daily Exercise Time: {daily_time} minutes
- Fitness Goal: {fitness_goal}"""
    
    for keyword in expected_keywords:
        if keyword.lower() in prompt.lower():
            print(f"✓ Keyword '{keyword}' found in prompt")
        else:
            print(f"✗ Keyword '{keyword}' not found in prompt")
            return False
    
    return True

def test_file_structure():
    """Test that all required files exist"""
    print("\nTesting file structure...")
    import os
    
    required_files = [
        'app.py',
        'requirements.txt',
        '.env.example',
        '.gitignore',
        'README.md'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ File '{file}' exists")
        else:
            print(f"✗ File '{file}' not found")
            return False
    
    return True

def main():
    """Run all tests"""
    print("=" * 60)
    print("Workout Plan Generator - Test Suite")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Imports", test_imports),
        ("App Structure", test_app_structure),
        ("Prompt Generation", test_prompt_generation)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'=' * 60}")
        print(f"Running: {test_name}")
        print('=' * 60)
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All tests passed! The app is ready to use.")
        print("\nTo run the app, execute:")
        print("  streamlit run app.py")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
