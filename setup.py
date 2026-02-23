from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="twitter-thread-writer",
    version="1.0.0",
    author="bigguybobby",
    description="AI-powered Twitter thread generator using Gemini API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/bigguybobby/twitter-thread-writer",
    py_modules=["thread_writer"],
    install_requires=[
        "click>=8.1.0",
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "google-generativeai>=0.3.0",
    ],
    entry_points={
        "console_scripts": [
            "thread-writer=thread_writer:cli",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Communications",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
)
