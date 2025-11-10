import requests
import re
import json

# Placeholder for API key - replace with your actual NewsAPI key
API_KEY = 'API Here'  # Get from https://newsapi.org/

def fetch_technology_headlines(api_key, num_headlines=5, timeout=10):
    """
    Fetches top technology headlines from NewsAPI.
    Handles timeout errors.
    """
    url = f'https://newsapi.org/v2/top-headlines?category=technology&apiKey={api_key}'
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        data = response.json()
        articles = data.get('articles', [])
        headlines = [article.get('title', '') for article in articles[:num_headlines]]
        return headlines
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again later.")
        return []
    except requests.exceptions.RequestException as e:
        print(f"Error fetching headlines: {e}")
        return []

def clean_headline(headline):
    """
    Cleans a headline by removing special characters and converting to title case.
    Handles empty or null values.
    """
    if not headline or headline is None:
        return "No headline available"
    # Remove special characters except spaces and alphanumeric
    cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', headline)
    # Convert to title case
    return cleaned.title()

def main():
    headlines = fetch_technology_headlines(API_KEY)
    if headlines:
        print("Top 5 Technology Headlines:")
        for i, headline in enumerate(headlines, 1):
            cleaned = clean_headline(headline)
            print(f"{i}. {cleaned}")
    else:
        print("No headlines fetched.")

if __name__ == "__main__":
    main()
