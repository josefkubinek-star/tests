# 🎭 GIF Responder

Describe any situation and get 5 perfect reaction GIFs instantly!

## ✨ Features

- 🔍 Intelligent GIF search based on your situation description
- 🎬 Returns 5 perfect reaction GIFs every time
- 🌐 Powered by Giphy API
- 💻 Simple command-line interface
- 🚀 Fast and easy to use

## 📋 Requirements

- Python 3.6+
- Giphy API key (free)

## 🚀 Quick Start

### 1. Get a Giphy API Key

1. Go to [Giphy Developers](https://developers.giphy.com/)
2. Create a free account
3. Create a new app and get your API key

### 2. Installation

```bash
# Clone the repository
git clone <repository-url>
cd tests

# Install dependencies
pip install -r requirements.txt

# Create your .env file
cp .env.example .env

# Edit .env and add your Giphy API key
# GIPHY_API_KEY=your_actual_api_key_here
```

### 3. Usage

**Interactive mode:**
```bash
python gif_responder.py
```

**Direct input:**
```bash
python gif_responder.py when you finally fix that bug
```

```bash
python gif_responder.py Monday morning at work
```

```bash
python gif_responder.py when someone says "it works on my machine"
```

## 📖 Examples

### Example 1: Celebration
```bash
$ python gif_responder.py when you deploy to production without bugs

🔍 Searching for perfect reaction GIFs...

======================================================================
🎬 Perfect Reaction GIFs for: 'when you deploy to production without bugs'
======================================================================

1. Happy Dance GIF
   🔗 View: https://giphy.com/gifs/...
   📎 Direct GIF: https://media.giphy.com/media/.../giphy.gif

2. Celebration GIF
   🔗 View: https://giphy.com/gifs/...
   📎 Direct GIF: https://media.giphy.com/media/.../giphy.gif

... (3 more GIFs)
```

### Example 2: Frustration
```bash
$ python gif_responder.py when the code works but you don't know why
```

## 🛠️ Technical Details

- **Language**: Python 3
- **API**: Giphy API v1
- **Dependencies**:
  - `requests` - HTTP library for API calls
  - `python-dotenv` - Environment variable management

## 📝 Project Structure

```
.
├── gif_responder.py    # Main application script
├── requirements.txt    # Python dependencies
├── .env.example       # Example environment configuration
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests!

## 📄 License

This project is open source and available for personal and educational use.

## 🎉 Have Fun!

Enjoy finding the perfect reaction GIFs for every situation! 🎊
