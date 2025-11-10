import requests
import csv
import os
from datetime import datetime

def get_weather(city, api_key):
    """
    Fetches current temperature and weather description for a given city using OpenWeatherMap API.
    Handles errors for invalid/missing API key or city not found.
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'  # Celsius
    }
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raises HTTPError for bad responses
        data = response.json()
        temperature = data['main']['temp']
        description = data['weather'][0]['description']
        return {
            'city': city,
            'temperature': temperature,
            'description': description,
            'timestamp': datetime.now().isoformat()
        }
    except requests.exceptions.HTTPError as e:
        if response.status_code == 401:
            raise ValueError("Invalid API key. Please check your OpenWeatherMap API key.")
        elif response.status_code == 404:
            raise ValueError(f"City '{city}' not found. Please check the city name.")
        else:
            raise ValueError(f"API request failed: {e}")
    except requests.exceptions.RequestException as e:
        raise ValueError(f"Network error: {e}")

def save_to_csv(data):
    """
    Saves weather data to a CSV file, avoiding duplicates.
    Handles file I/O exceptions.
    """
    filename = 'weather_data.csv'
    file_exists = os.path.isfile(filename)
    try:
        with open(filename, 'a', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['city', 'temperature', 'description', 'timestamp']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            # Check for duplicates
            if file_exists:
                with open(filename, 'r', newline='', encoding='utf-8') as readfile:
                    reader = csv.DictReader(readfile)
                    for row in reader:
                        if (row['city'] == data['city'] and
                            row['temperature'] == str(data['temperature']) and
                            row['description'] == data['description']):
                            print("Duplicate entry found. Not saving.")
                            return
            writer.writerow(data)
            print(f"Weather data saved to {filename}")
    except IOError as e:
        raise IOError(f"File I/O error: {e}")

def main():
    """
    Main function to prompt user for inputs and fetch/save weather data.
    """
    api_key = input("Enter your OpenWeatherMap API key: ").strip()
    if not api_key:
        print("API key is required.")
        return
    city = input("Enter the city name: ").strip()
    if not city:
        print("City name is required.")
        return
    try:
        weather_data = get_weather(city, api_key)
        print(f"Weather in {city}: {weather_data['temperature']}°C, {weather_data['description']}")
        save_to_csv(weather_data)
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
