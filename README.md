# CineSage - Movie Information Chatbot

A Python-based chatbot that extracts and provides structured information about movies using AI.

## Features

- **Conversational Chatbot** - Chat with different AI personalities (Angry, Sad, Funny)
- **Movie Information Extraction** - Extract structured data from movie descriptions
- **Web Interface** - User-friendly Streamlit UI for easy interaction

## Project Structure

```
chatbot/
├── chatbot.py           # Main conversational chatbot
├── CineSage/
│   ├── core.py          # Movie info extraction logic
│   ├── ui.py            # Streamlit web interface
│   ├── structured.py    # Structured data handling
│   └── structuredui.py  # UI utilities
└── README.md
```

## Requirements

- Python 3.8+
- LangChain
- MistralAI
- Streamlit
- python-dotenv

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install langchain langchain-mistralai streamlit python-dotenv
```

3. Create a `.env` file and add your MistralAI API key:
```
MISTRAL_API_KEY=your_api_key_here
```

## Usage

### Conversational Chatbot
```bash
python chatbot.py
```
Choose a mode (Angry, Sad, or Funny) and start chatting!

### Movie Information Extraction
```bash
streamlit run CineSage/ui.py
```
Paste a movie description to extract structured information.

## How It Works

1. **chatbot.py** - Uses MistralAI to have conversations with different personality modes
2. **core.py** - Extracts movie details like title, genre, cast, plot, and themes
3. **ui.py** - Provides a web interface for easy movie information extraction

## License

MIT
