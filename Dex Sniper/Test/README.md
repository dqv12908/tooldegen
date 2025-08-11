# Google Trends Scraper

This Python script fetches the top 5 trending searches from Google Trends in the last 4 hours.

## Installation

1. Make sure you have Python 3.7+ installed on your system
2. Install the required packages:
```bash
pip install -r requirements.txt
```

## Usage

Run the script using:
```bash
python trends.py
```

The script will display:
- The top 5 trending searches
- A related query for each trending search
- The timestamp of when the data was fetched

## Features

- Fetches real-time trending searches from Google Trends
- Shows related queries for each trending search
- Displays timestamp of when the data was retrieved
- Error handling for API requests

## Note

The Google Trends API has rate limits, so please use the script responsibly. 