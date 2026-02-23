#!/usr/bin/env python3
"""
AI-Powered Twitter Thread Writer
Generates viral Twitter/X threads using Gemini API
"""

import os
import sys
import re
import click
import requests
from typing import List, Optional
from bs4 import BeautifulSoup
import google.generativeai as genai


class ThreadWriter:
    """Main class for generating Twitter threads"""
    
    THREAD_TEMPLATES = {
        'professional': {
            'hook_style': 'Start with a compelling statistic or industry insight',
            'tone': 'professional, authoritative, data-driven',
            'cta_style': 'encourage engagement with thought-provoking questions'
        },
        'casual': {
            'hook_style': 'Start with a relatable story or personal experience',
            'tone': 'conversational, friendly, approachable',
            'cta_style': 'ask for opinions and experiences'
        },
        'provocative': {
            'hook_style': 'Start with a controversial take or bold statement',
            'tone': 'bold, contrarian, attention-grabbing',
            'cta_style': 'challenge conventional wisdom and spark debate'
        },
        'educational': {
            'hook_style': 'Start with a surprising fact or common misconception',
            'tone': 'informative, clear, step-by-step',
            'cta_style': 'invite questions and further discussion'
        },
        'storytelling': {
            'hook_style': 'Start with an engaging narrative hook',
            'tone': 'narrative, emotional, journey-focused',
            'cta_style': 'ask readers to share their own stories'
        }
    }
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize with Gemini API key"""
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def fetch_url_content(self, url: str) -> str:
        """Fetch and extract content from URL"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(['script', 'style', 'nav', 'footer', 'header']):
                script.decompose()
            
            # Get text content
            text = soup.get_text(separator='\n', strip=True)
            
            # Clean up whitespace
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            content = '\n'.join(lines)
            
            # Limit to first 4000 characters for processing
            return content[:4000]
        
        except Exception as e:
            raise Exception(f"Failed to fetch URL content: {str(e)}")
    
    def generate_thread(
        self,
        topic: str,
        tone: str = 'professional',
        min_tweets: int = 5,
        max_tweets: int = 15,
        content: Optional[str] = None
    ) -> List[str]:
        """Generate a Twitter thread using Gemini API"""
        
        if tone not in self.THREAD_TEMPLATES:
            raise ValueError(f"Invalid tone. Choose from: {', '.join(self.THREAD_TEMPLATES.keys())}")
        
        template = self.THREAD_TEMPLATES[tone]
        
        prompt = f"""Create a viral Twitter/X thread about: {topic}

{'Based on this content:\n' + content + '\n\n' if content else ''}

Requirements:
- {min_tweets} to {max_tweets} tweets
- {template['hook_style']}
- Tone: {template['tone']}
- {template['cta_style']}
- Each tweet must be under 280 characters
- Use numbered format (1/, 2/, 3/, etc.)
- Include relevant emojis where appropriate
- Make the first tweet extremely engaging (hook)
- Include a strong call-to-action in the final tweet
- Use line breaks for readability
- Make it shareable and engaging

Format each tweet on a new line starting with the number (e.g., "1/", "2/", etc.)
Do NOT include any explanations or meta-commentary, ONLY the thread content.
"""
        
        try:
            response = self.model.generate_content(prompt)
            thread_text = response.text
            
            # Parse tweets
            tweets = self.parse_thread(thread_text)
            
            # Validate and adjust
            tweets = self.validate_tweets(tweets, max_tweets)
            
            return tweets
        
        except Exception as e:
            raise Exception(f"Failed to generate thread: {str(e)}")
    
    def parse_thread(self, thread_text: str) -> List[str]:
        """Parse thread text into individual tweets"""
        tweets = []
        
        # Split by numbered format (1/, 2/, 3/, etc.)
        parts = re.split(r'\n(?=\d+/)', thread_text)
        
        for part in parts:
            part = part.strip()
            if not part:
                continue
            
            # Remove the number prefix for the actual tweet content
            match = re.match(r'^\d+/\s*(.*)', part, re.DOTALL)
            if match:
                tweet = match.group(1).strip()
            else:
                tweet = part
            
            if tweet:
                tweets.append(tweet)
        
        return tweets
    
    def validate_tweets(self, tweets: List[str], max_tweets: int) -> List[str]:
        """Validate and truncate tweets to 280 characters"""
        validated = []
        
        for i, tweet in enumerate(tweets[:max_tweets], 1):
            # Twitter counts characters differently for URLs and emojis,
            # but we'll use a simple 280 character limit
            if len(tweet) > 280:
                # Try to truncate at last sentence or word
                truncated = tweet[:277] + '...'
                validated.append(truncated)
            else:
                validated.append(tweet)
        
        return validated
    
    def format_thread(self, tweets: List[str], numbered: bool = True) -> str:
        """Format tweets for display"""
        formatted = []
        
        for i, tweet in enumerate(tweets, 1):
            prefix = f"{i}/" if numbered else ""
            char_count = len(tweet)
            
            formatted.append(f"{prefix} {tweet}\n[{char_count} chars]\n")
        
        return "\n".join(formatted)


@click.group()
def cli():
    """AI-Powered Twitter Thread Writer"""
    pass


@cli.command()
@click.argument('topic')
@click.option('--url', '-u', help='URL to research and create thread from')
@click.option('--tone', '-t', 
              type=click.Choice(['professional', 'casual', 'provocative', 'educational', 'storytelling']),
              default='professional',
              help='Thread tone/style')
@click.option('--min-tweets', '-m', default=5, help='Minimum number of tweets')
@click.option('--max-tweets', '-M', default=15, help='Maximum number of tweets')
@click.option('--output', '-o', help='Output file (optional)')
def generate(topic, url, tone, min_tweets, max_tweets, output):
    """Generate a Twitter thread about a topic"""
    
    try:
        writer = ThreadWriter()
        
        content = None
        if url:
            click.echo(f"📥 Fetching content from {url}...")
            content = writer.fetch_url_content(url)
            click.echo(f"✓ Fetched {len(content)} characters\n")
        
        click.echo(f"✨ Generating {tone} thread about: {topic}...")
        tweets = writer.generate_thread(
            topic=topic,
            tone=tone,
            min_tweets=min_tweets,
            max_tweets=max_tweets,
            content=content
        )
        
        click.echo(f"✓ Generated {len(tweets)} tweets\n")
        click.echo("=" * 60)
        
        formatted = writer.format_thread(tweets)
        click.echo(formatted)
        
        if output:
            with open(output, 'w') as f:
                f.write('\n'.join(tweets))
            click.echo(f"\n💾 Saved to {output}")
        
        click.echo("=" * 60)
        click.echo("\n💡 Tip: Review and customize before posting!")
        
    except Exception as e:
        click.echo(f"❌ Error: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
def list_tones():
    """List available thread tones/styles"""
    click.echo("Available tones:\n")
    
    for tone, config in ThreadWriter.THREAD_TEMPLATES.items():
        click.echo(f"  {tone.upper()}")
        click.echo(f"    Hook: {config['hook_style']}")
        click.echo(f"    Tone: {config['tone']}")
        click.echo(f"    CTA: {config['cta_style']}\n")


@cli.command()
@click.argument('topic')
@click.option('--url', '-u', help='URL to research')
def preview(topic, url):
    """Preview what will be researched (dry run)"""
    
    click.echo(f"Topic: {topic}")
    
    if url:
        try:
            writer = ThreadWriter()
            content = writer.fetch_url_content(url)
            click.echo(f"\nFetched content ({len(content)} chars):")
            click.echo("-" * 60)
            click.echo(content[:500] + "..." if len(content) > 500 else content)
        except Exception as e:
            click.echo(f"❌ Error fetching URL: {str(e)}", err=True)


if __name__ == '__main__':
    cli()
