import requests
from bs4 import BeautifulSoup
import json
import os
import random

def fetch_random_article() -> str:
    """
    Fetches a random Wikipedia article and returns its content.

    Returns:
        str: The HTML content of the fetched article.
    """
    try:
        response = requests.get("https://en.wikipedia.org/wiki/Special:Random")
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching random article: {e}")
        return None

def parse_article_content(html: str) -> str:
    """
    Parses the HTML content of a Wikipedia article and extracts its text.

    Args:
        html (str): The HTML content of the article.

    Returns:
        str: The extracted text content.
    """
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text()

def save_article_to_file(article_content: str, filename: str) -> None:
    """
    Saves the content of a Wikipedia article to a file.

    Args:
        article_content (str): The content of the article to be saved.
        filename (str): The name of the file where the content will be saved.
    """
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(article_content)
        print(f"Article saved to {filename}")
    except Exception as e:
        print(f"Error saving article: {e}")

def main() -> None:
    """
    The main entry point of the script.
    """
    # Fetch a random article
    article_html = fetch_random_article()
    if article_html is None:
        return

    # Parse the article content
    article_content = parse_article_content(article_html)

    # Generate a unique filename for the saved article
    filename = f"random-article-{random.randint(1000, 9999)}.txt"
    save_article_to_file(article_content, filename)

if __name__ == "__main__":
    main()