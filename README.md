# Python Weather Forecast Console Application

A simple console-based weather forecast application built with Python.
The program allows users to enter a city name and retrieve the current weather information including temperature, humidity, and weather condition.

The application fetches real-time data using the Open-Meteo API and displays it in a clean, formatted report inside the terminal.

## Features
- Get real-time weather data for any city
- Uses geocoding to convert city names into coordinates
- Clean formatted weather report in the terminal
- Error handling for:
	- Empty city input
	- Network errors
	- API request timeouts
	- City not found
	- Invalid user choices
- Allows users to check multiple cities in a loop

## Technologies Used
- Python
- Sublime Text Editor
- Open-Meteo Weather API

## How to Run
1. Download or clone the repository
2. Open a terminal in project folder
3. Run the program:
	python main.py