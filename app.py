import streamlit as st
import ollama
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Workout Plan Generator",
    page_icon="💪",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #FF6B6B;
    }
    .workout-plan {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

def generate_workout_plan_ollama(age, health_conditions, daily_time, fitness_goal, model_name="gemma2:2b"):
    """Generate workout plan using Ollama"""
    prompt = f"""Create a detailed 7-day personalized workout plan based on the following information:

- Age: {age} years
- Health Conditions: {health_conditions}
- Available Daily Exercise Time: {daily_time} minutes
- Fitness Goal: {fitness_goal}

Please provide a structured weekly workout plan with:
- Day-by-day breakdown (Monday through Sunday)
- Specific exercises for each day
- Sets and repetitions
- Duration for each exercise
- Rest days if needed
- Safety tips considering the health conditions

Format the plan clearly with day headers and exercise details."""

    try:
        response = ollama.chat(
            model=model_name,
            messages=[{
                'role': 'user',
                'content': prompt
            }]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error generating workout plan with Ollama: {str(e)}\n\nPlease make sure Ollama is installed and the model is downloaded. Run: ollama pull {model_name}"

def generate_workout_plan_openrouter(age, health_conditions, daily_time, fitness_goal, api_key):
    """Generate workout plan using OpenRouter (Qwen3 14B)"""
    prompt = f"""Create a detailed 7-day personalized workout plan based on the following information:

- Age: {age} years
- Health Conditions: {health_conditions}
- Available Daily Exercise Time: {daily_time} minutes
- Fitness Goal: {fitness_goal}

Please provide a structured weekly workout plan with:
- Day-by-day breakdown (Monday through Sunday)
- Specific exercises for each day
- Sets and repetitions
- Duration for each exercise
- Rest days if needed
- Safety tips considering the health conditions

Format the plan clearly with day headers and exercise details."""

    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key
        )
        
        response = client.chat.completions.create(
            model="qwen/qwen-2-7b-instruct",  # Using Qwen 7B as 14B might not be available
            messages=[{
                "role": "user",
                "content": prompt
            }]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating workout plan with OpenRouter: {str(e)}\n\nPlease check your API key and internet connection."

def main():
    # Header
    st.title("💪 AI Workout Plan Generator")
    st.markdown("### Get your personalized 7-day workout plan powered by AI")
    st.markdown("---")
    
    # Sidebar for model selection
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        model_choice = st.radio(
            "Select AI Model:",
            ["Ollama (Local)", "OpenRouter (Cloud)"],
            help="Choose between local Ollama models or cloud-based OpenRouter"
        )
        
        if model_choice == "Ollama (Local)":
            st.info("📝 **Ollama Setup Required**\n\nMake sure Ollama is installed and running.")
            ollama_model = st.selectbox(
                "Select Ollama Model:",
                ["gemma2:2b", "gemma2:9b", "llama3.2:1b", "llama3.2:3b"],
                help="Smaller models (2b, 1b) are faster but less detailed"
            )
        else:
            st.info("🔑 **API Key Required**\n\nGet your API key from [OpenRouter](https://openrouter.ai/)")
            api_key = st.text_input(
                "OpenRouter API Key:",
                type="password",
                value=os.getenv("OPENROUTER_API_KEY", ""),
                help="Enter your OpenRouter API key"
            )
        
        st.markdown("---")
        st.markdown("### About")
        st.markdown("This app generates personalized workout plans using advanced AI models.")
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Personal Information")
        age = st.number_input(
            "Your Age:",
            min_value=10,
            max_value=100,
            value=30,
            help="Enter your age in years"
        )
        
        health_conditions = st.text_area(
            "Health Conditions:",
            placeholder="e.g., No conditions, knee pain, back problems, etc.",
            help="List any health conditions or injuries we should consider",
            height=100
        )
    
    with col2:
        st.subheader("🎯 Fitness Goals")
        daily_time = st.slider(
            "Daily Exercise Time (minutes):",
            min_value=15,
            max_value=180,
            value=45,
            step=15,
            help="How many minutes can you exercise each day?"
        )
        
        fitness_goal = st.selectbox(
            "Primary Fitness Goal:",
            ["Lose Weight", "Gain Muscle", "General Fitness", "Improve Endurance"],
            help="Select your main fitness objective"
        )
    
    st.markdown("---")
    
    # Generate button
    if st.button("🚀 Generate My Workout Plan", use_container_width=True):
        if not health_conditions.strip():
            health_conditions = "No specific health conditions mentioned"
        
        # Validation for OpenRouter
        if model_choice == "OpenRouter (Cloud)":
            if not api_key or api_key == "your_api_key_here":
                st.error("⚠️ Please enter a valid OpenRouter API key in the sidebar.")
                return
        
        with st.spinner("🤖 AI is creating your personalized workout plan..."):
            # Generate workout plan based on model choice
            if model_choice == "Ollama (Local)":
                workout_plan = generate_workout_plan_ollama(
                    age, health_conditions, daily_time, fitness_goal, ollama_model
                )
            else:
                workout_plan = generate_workout_plan_openrouter(
                    age, health_conditions, daily_time, fitness_goal, api_key
                )
        
        # Display results
        st.success("✅ Your workout plan is ready!")
        
        st.markdown("### 📅 Your 7-Day Workout Plan")
        st.markdown('<div class="workout-plan">', unsafe_allow_html=True)
        st.markdown(workout_plan)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download button
        st.download_button(
            label="📥 Download Workout Plan",
            data=workout_plan,
            file_name="my_workout_plan.txt",
            mime="text/plain"
        )
        
        # Disclaimer
        st.markdown("---")
        st.warning("⚠️ **Disclaimer:** This workout plan is generated by AI and should not replace professional medical or fitness advice. Always consult with a healthcare provider before starting any new exercise program.")

if __name__ == "__main__":
    main()
