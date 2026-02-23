# 🧵 AI-Powered Twitter Thread Writer

Generate viral Twitter/X threads using Google's Gemini API. Perfect for content creators, marketers, and social media managers.

## Features

- 🎯 **Topic or URL Input** - Generate threads from topics or by scraping web content
- 🎨 **5 Tone Styles** - Professional, casual, provocative, educational, storytelling
- ✅ **Character Validation** - Automatic 280-char limit enforcement
- 📊 **Smart Formatting** - Numbered tweets, hooks, CTAs
- 🔥 **Viral Templates** - Built-in patterns for maximum engagement
- 🚀 **CLI Interface** - Easy to use command-line tool

## Installation

```bash
# Clone the repository
git clone https://github.com/bigguybobby/twitter-thread-writer.git
cd twitter-thread-writer

# Install dependencies
pip install -r requirements.txt

# Set up your Gemini API key
export GEMINI_API_KEY="your-api-key-here"
```

### Get a Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key and add it to your environment:
   ```bash
   echo 'export GEMINI_API_KEY="your-key-here"' >> ~/.bashrc
   source ~/.bashrc
   ```

## Usage

### Basic Usage

Generate a thread about a topic:

```bash
python thread_writer.py generate "The rise of AI agents in 2026"
```

### With URL Research

Generate a thread based on an article:

```bash
python thread_writer.py generate "AI Safety" --url "https://openai.com/research/ai-safety"
```

### Different Tones

```bash
# Professional tone (data-driven, authoritative)
python thread_writer.py generate "Web3 Gaming" --tone professional

# Casual tone (friendly, relatable)
python thread_writer.py generate "Remote Work Tips" --tone casual

# Provocative tone (bold, contrarian)
python thread_writer.py generate "The Future of Social Media" --tone provocative

# Educational tone (clear, step-by-step)
python thread_writer.py generate "How Blockchain Works" --tone educational

# Storytelling tone (narrative, emotional)
python thread_writer.py generate "My Journey in Tech" --tone storytelling
```

### Custom Length

```bash
# Short thread (5-8 tweets)
python thread_writer.py generate "Quick productivity hack" --min-tweets 5 --max-tweets 8

# Long thread (10-15 tweets)
python thread_writer.py generate "Comprehensive guide to NFTs" --min-tweets 10 --max-tweets 15
```

### Save to File

```bash
python thread_writer.py generate "AI in Healthcare" --output thread.txt
```

### List Available Tones

```bash
python thread_writer.py list-tones
```

### Preview URL Content

Test what content will be fetched from a URL:

```bash
python thread_writer.py preview "AI News" --url "https://example.com/ai-article"
```

## Example Output

```
✨ Generating professional thread about: The rise of AI agents...
✓ Generated 8 tweets

============================================================
1/ AI agents are transforming how we work, and the data is staggering: 67% of companies are now deploying autonomous agents in production. Here's what you need to know 🧵👇
[178 chars]

2/ Unlike traditional automation, AI agents make decisions independently. They learn, adapt, and optimize without constant human oversight. Think of them as digital employees, not just tools.
[193 chars]

3/ The key difference? Context. Modern agents maintain memory across conversations, understand nuance, and can chain multiple tasks together seamlessly.
[151 chars]

4/ Three main categories are emerging:
- Task agents (execute specific workflows)
- Research agents (gather and synthesize information)
- Social agents (manage communications)
[172 chars]

5/ Real-world impact: Customer service teams using AI agents report 40% faster resolution times and 25% higher satisfaction scores. The efficiency gains are measurable.
[169 chars]

6/ But here's the challenge: Trust. How do you verify an agent's decisions? How do you ensure alignment with your goals? These aren't solved problems yet.
[154 chars]

7/ The successful approach? Human-AI collaboration. Agents handle repetitive tasks, humans handle judgment calls. It's augmentation, not replacement.
[148 chars]

8/ What's your take? Are you using AI agents in your workflow? What's been your biggest win or challenge? Drop your experience below! 👇
[134 chars]

============================================================

💡 Tip: Review and customize before posting!
```

## Command Reference

### Generate Command

```bash
python thread_writer.py generate TOPIC [OPTIONS]
```

**Arguments:**
- `TOPIC` - The main topic for your thread (required)

**Options:**
- `--url, -u` - URL to research and extract content from
- `--tone, -t` - Thread style: professional, casual, provocative, educational, storytelling (default: professional)
- `--min-tweets, -m` - Minimum number of tweets (default: 5)
- `--max-tweets, -M` - Maximum number of tweets (default: 15)
- `--output, -o` - Save thread to a file

### List Tones Command

```bash
python thread_writer.py list-tones
```

Shows all available tones with their characteristics.

### Preview Command

```bash
python thread_writer.py preview TOPIC --url URL
```

Test URL fetching without generating a thread.

## Tone Styles Explained

### Professional
- **Best for:** Business insights, industry analysis, research findings
- **Hook:** Compelling statistics or industry insights
- **Tone:** Authoritative, data-driven
- **Example:** "67% of Fortune 500 companies now use AI agents. Here's why 🧵"

### Casual
- **Best for:** Personal experiences, lifestyle tips, relatable content
- **Hook:** Personal stories or everyday situations
- **Tone:** Conversational, friendly
- **Example:** "So I tried AI agents for a week and here's what happened..."

### Provocative
- **Best for:** Hot takes, controversial opinions, challenging norms
- **Hook:** Bold or contrarian statements
- **Tone:** Attention-grabbing, debate-sparking
- **Example:** "Hot take: AI agents will make 90% of middle management obsolete"

### Educational
- **Best for:** Tutorials, explainers, how-to guides
- **Hook:** Surprising facts or common misconceptions
- **Tone:** Clear, informative, step-by-step
- **Example:** "Most people misunderstand how AI agents work. Let me explain 🧵"

### Storytelling
- **Best for:** Customer stories, founder journeys, case studies
- **Hook:** Narrative hook that draws readers in
- **Tone:** Emotional, journey-focused
- **Example:** "Last year I built my first AI agent. It failed spectacularly. Here's what I learned..."

## Tips for Viral Threads

1. **Strong Hook** - First tweet determines 80% of engagement
2. **Value First** - Lead with insight, not promotion
3. **Use Numbers** - Lists and stats perform better
4. **Add Emojis** - But don't overdo it (2-3 per thread max)
5. **End with CTA** - Ask questions, request engagement
6. **One Idea Per Tweet** - Keep it scannable
7. **Use Line Breaks** - Whitespace improves readability
8. **Test Tones** - Generate multiple versions and compare

## Advanced Usage

### Batch Generation

Generate multiple threads at once:

```bash
#!/bin/bash
for topic in "AI" "Web3" "Remote Work"; do
  python thread_writer.py generate "$topic" --output "${topic// /_}.txt"
done
```

### Integration with Posting Tools

Combine with tools like `twurl` or Twitter API clients:

```bash
python thread_writer.py generate "My topic" --output thread.txt
# Then use your preferred Twitter posting tool
```

## Architecture

```
thread_writer.py
├── ThreadWriter (main class)
│   ├── fetch_url_content() - Scrapes and extracts webpage content
│   ├── generate_thread() - Calls Gemini API with optimized prompts
│   ├── parse_thread() - Extracts individual tweets from response
│   ├── validate_tweets() - Enforces 280-char limit
│   └── format_thread() - Formats for display
└── CLI Commands (via Click)
    ├── generate - Main thread generation
    ├── list-tones - Show available styles
    └── preview - Test URL fetching
```

## Troubleshooting

### "GEMINI_API_KEY not found"

Make sure you've set the environment variable:
```bash
export GEMINI_API_KEY="your-key-here"
```

### "Failed to fetch URL content"

Some websites block scraping. Try:
- Using a different URL
- Copying the content manually and using just the topic

### Character Count Issues

The tool automatically truncates tweets over 280 characters. If you need more control:
- Use a more specific topic
- Reduce `--max-tweets` for more focused content
- Edit the generated thread manually

### Rate Limits

Gemini API has rate limits. If you hit them:
- Wait a few minutes
- Reduce the number of requests
- Check your API quota at Google AI Studio

## Contributing

Contributions welcome! Feel free to:
- Add new tone templates
- Improve URL scraping
- Add more formatting options
- Enhance prompt engineering

## License

MIT License - feel free to use commercially or personally.

## Credits

Built for the NEAR AI Agent Marketplace by [@bigguybobby](https://github.com/bigguybobby)

Powered by:
- Google Gemini API for generation
- Click for CLI interface
- BeautifulSoup for web scraping

## Support

Issues or questions? Open an issue on GitHub or reach out on Twitter.

---

**Pro tip:** The best threads come from editing AI output. Use this tool as a starting point, then add your personal voice and insights! 🚀
