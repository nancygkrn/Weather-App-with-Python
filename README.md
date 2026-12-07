# Weather App

A command-line weather app built with Python. Enter a city and get today's
temperature and a daily forecast.


## Features
- Current temperature for any city
- Daily forecast with weekday names
- Coloured output using the `rich` library
- Friendly messages for unknown cities or connection problems

## Built with
Python, `requests`, `rich`, and the [SheCodes Weather API](https://www.shecodes.io/)

## How to run
1. Clone the repo and open the folder.
2. Install the libraries: `pip3 install -r requirements.txt`
3. Copy `config_example.py` to `config.py` and add your own API key.
4. Run: `python3 weather_forecast.py`

## What I learned
- Calling an API and reading JSON
- Keeping secrets out of GitHub
- Handling errors
