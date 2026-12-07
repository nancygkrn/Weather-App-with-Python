import requests
from rich import print
from datetime import datetime
from config import api_key

def display_temperature(day, temperature, unit='C'):
  """Displays a temperature message for a day"""
  print(f"[blue]{day}[/blue]:{round(temperature)}°{unit}")


def display_current_weather(city):
  """Shows the current temperature"""
  api_url=f"https://api.shecodes.io/weather/v1/current?query={city}&key={api_key}"
  response=requests.get(api_url)
  current_weather_data= response.json()
  current_weather_city=current_weather_data['city']
  current_weather_temperature=current_weather_data['temperature']['current']
  display_temperature("Today", round(current_weather_temperature))

def display_forecast_weather(city):
  """Shows the forecasted temperature"""
  api_url=f"https://api.shecodes.io/weather/v1/forecast?query={city}&key={api_key}"
  response=requests.get(api_url)
  forecast_weather_data= response.json()
  print("\n[green bold]Forecast:[/green bold]")

  for day in forecast_weather_data['daily']:
    timestamp=day['time']
    date=datetime.fromtimestamp(timestamp)
    formatted_date=date.strftime("%A")
    temperature=day['temperature']['day']
    if date.date()!=datetime.today().date():
      display_temperature(formatted_date,round(temperature) )

def welcome():
  """Displays a welcome message"""
  print("[purple bold]Welcome to my weather app[/purple bold]")

def credit():
  """Displays a credit message"""
  print("\n[yellow bold]This app was developed by Nancy G.[/yellow bold]")



welcome()
city_name =input("Enter a city ")
city_name=city_name.strip()

if city_name:
  display_current_weather(city_name)
  print()
  display_forecast_weather(city_name)
  credit()

else:
  print("Please try again with a city")
