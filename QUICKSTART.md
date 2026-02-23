# Quick Start Guide

Get up and running in 5 minutes!

## 1. Install

```bash
git clone https://github.com/bigguybobby/twitter-thread-writer.git
cd twitter-thread-writer
pip install -r requirements.txt
```

## 2. Get API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your key

## 3. Set Environment Variable

```bash
# Linux/Mac
export GEMINI_API_KEY="your-api-key-here"

# Windows
set GEMINI_API_KEY=your-api-key-here

# Or add to ~/.bashrc or ~/.zshrc for permanent setup:
echo 'export GEMINI_API_KEY="your-key"' >> ~/.bashrc
source ~/.bashrc
```

## 4. Generate Your First Thread

```bash
python thread_writer.py generate "The future of AI"
```

That's it! You'll see a generated thread with 5-15 tweets.

## 5. Try Different Styles

```bash
# Professional (data-driven)
python thread_writer.py generate "AI in healthcare" --tone professional

# Casual (friendly)
python thread_writer.py generate "Work from home tips" --tone casual

# Provocative (bold takes)
python thread_writer.py generate "Social media is broken" --tone provocative

# Educational (how-to)
python thread_writer.py generate "How blockchain works" --tone educational

# Storytelling (narrative)
python thread_writer.py generate "My startup journey" --tone storytelling
```

## 6. Generate from URL

```bash
python thread_writer.py generate "AI Safety" --url "https://openai.com/research/safety"
```

## Common Commands

```bash
# Save to file
python thread_writer.py generate "Topic" --output thread.txt

# Custom length (5-8 tweets)
python thread_writer.py generate "Topic" --min-tweets 5 --max-tweets 8

# List available tones
python thread_writer.py list-tones

# Preview URL content (test scraping)
python thread_writer.py preview "Topic" --url "https://example.com"
```

## Troubleshooting

### "GEMINI_API_KEY not found"
- Make sure you exported the variable in the same terminal session
- Or add it to your shell config file (.bashrc, .zshrc)

### "Failed to fetch URL"
- Some sites block scraping
- Try a different URL or use just the topic without --url

### Rate limit errors
- Wait a few minutes
- Gemini API has free tier limits

## Next Steps

- Read the full [README.md](README.md) for all features
- Check [example_threads.md](example_threads.md) for inspiration
- Customize prompts in `thread_writer.py` for your style

---

**Pro Tip:** Always review and edit AI-generated content before posting. Add your personal voice and insights to make it truly yours! 🚀
