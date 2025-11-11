# 💪 AI Workout Plan Generator

A web application built with Streamlit that generates personalized 7-day workout plans using advanced AI models. Choose between local AI models via Ollama or cloud-based models via OpenRouter.

## ✨ Features

- **Personalized Workout Plans**: Get custom 7-day workout routines based on your age, health conditions, available time, and fitness goals
- **Multiple AI Models**: 
  - Local models via Ollama (Gemma2, Llama3.2)
  - Cloud models via OpenRouter (Qwen)
- **Clean, Intuitive UI**: Easy-to-use interface built with Streamlit
- **Downloadable Plans**: Save your workout plan as a text file
- **Flexible Options**: Support for different fitness goals (lose weight, gain muscle, improve endurance)

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- (Optional) Ollama installed for local AI models
- (Optional) OpenRouter API key for cloud-based models

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/dovistudio-cpu/UAB_Sveikata_agentas.git
   cd UAB_Sveikata_agentas
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional):**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenRouter API key if using cloud models
   ```

### Running the Application

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

## 🔧 Configuration

### Option 1: Using Ollama (Local Models)

1. **Install Ollama:**
   - Visit [ollama.ai](https://ollama.ai) and download for your OS
   - Or use: `curl -fsSL https://ollama.ai/install.sh | sh` (Linux/Mac)

2. **Download a model:**
   ```bash
   # For faster, lighter models (recommended for testing)
   ollama pull gemma2:2b
   ollama pull llama3.2:1b
   
   # For better quality (requires more resources)
   ollama pull gemma2:9b
   ollama pull llama3.2:3b
   ```

3. **Run the app** and select "Ollama (Local)" in the sidebar

### Option 2: Using OpenRouter (Cloud Models)

1. **Get an API key:**
   - Sign up at [OpenRouter](https://openrouter.ai/)
   - Generate an API key from your dashboard

2. **Configure the API key:**
   - Enter it directly in the app's sidebar, or
   - Add it to your `.env` file:
     ```
     OPENROUTER_API_KEY=your_api_key_here
     ```

3. **Run the app** and select "OpenRouter (Cloud)" in the sidebar

## 📖 Usage

1. **Select your AI model** in the sidebar (Ollama or OpenRouter)
2. **Enter your information:**
   - Age
   - Health conditions or injuries
   - Available daily exercise time
   - Fitness goal
3. **Click "Generate My Workout Plan"**
4. **Review your personalized 7-day plan**
5. **Download the plan** for future reference

## 🏗️ Project Structure

```
UAB_Sveikata_agentas/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## 🛠️ Technical Details

### Dependencies

- **Streamlit**: Web framework for the UI
- **Ollama**: Python client for local AI models
- **OpenAI**: Client library for OpenRouter API
- **python-dotenv**: Environment variable management

### Supported Models

**Ollama (Local):**
- gemma2:2b (fast, lightweight)
- gemma2:9b (higher quality)
- llama3.2:1b (very fast, minimal resources)
- llama3.2:3b (balanced performance)

**OpenRouter (Cloud):**
- Qwen models (high quality, requires API key)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## ⚠️ Disclaimer

This workout plan generator is powered by AI and is intended for informational purposes only. Always consult with a healthcare provider or certified fitness professional before starting any new exercise program, especially if you have pre-existing health conditions.

## 📝 License

This project is open source and available under the MIT License.

## 🙋 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the [Ollama documentation](https://github.com/ollama/ollama)
- Visit [OpenRouter documentation](https://openrouter.ai/docs)

---

Made with ❤️ for fitness enthusiasts
