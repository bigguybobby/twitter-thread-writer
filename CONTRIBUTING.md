# Contributing to Twitter Thread Writer

Thanks for your interest in contributing! Here's how you can help:

## Ways to Contribute

1. **Add New Tone Templates** - Create new thread styles in `THREAD_TEMPLATES`
2. **Improve Prompts** - Enhance the Gemini API prompts for better output
3. **Better URL Scraping** - Handle more websites and content types
4. **Testing** - Add unit tests and integration tests
5. **Documentation** - Improve README, add tutorials
6. **Bug Fixes** - Fix issues and improve stability

## Development Setup

```bash
# Fork and clone the repo
git clone https://github.com/YOUR_USERNAME/twitter-thread-writer.git
cd twitter-thread-writer

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .

# Set up your API key
export GEMINI_API_KEY="your-key-here"
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings to functions and classes
- Keep functions focused and modular

## Adding a New Tone

To add a new tone template:

1. Add it to `THREAD_TEMPLATES` dict in `thread_writer.py`:

```python
'your_tone_name': {
    'hook_style': 'How to start the first tweet',
    'tone': 'overall tone and style',
    'cta_style': 'how to end and call to action'
}
```

2. Update the `--tone` choices in the CLI
3. Add an example to `example_threads.md`
4. Update the README

## Testing Your Changes

```bash
# Test basic generation
python thread_writer.py generate "Test topic" --tone your_new_tone

# Test with URL
python thread_writer.py generate "Test" --url "https://example.com" --tone your_new_tone

# Test different lengths
python thread_writer.py generate "Test" --min-tweets 5 --max-tweets 10
```

## Submitting Changes

1. Create a new branch: `git checkout -b feature/your-feature-name`
2. Make your changes and commit: `git commit -m "Add feature: description"`
3. Push to your fork: `git push origin feature/your-feature-name`
4. Open a Pull Request with:
   - Clear description of changes
   - Examples or screenshots if applicable
   - Reference any related issues

## Areas for Improvement

Current opportunities:

- **Error Handling** - More graceful handling of API errors
- **Caching** - Cache Gemini responses to avoid redundant calls
- **Templates** - More sophisticated prompt templates
- **Output Formats** - Export to JSON, CSV, or direct Twitter API posting
- **Analytics** - Predict thread virality score
- **Multi-language** - Support for non-English threads
- **Image Support** - Generate threads with image suggestions

## Questions?

Open an issue or reach out! All contributions are appreciated. 🙏
