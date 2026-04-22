import requests

# ANSI Color codes
C = "\033[96m"  # CYAN
G = "\033[92m"  # GREEN
Y = "\033[93m"  # YELLOW
B = "\033[1m"   # BOLD
RS = "\033[0m"  # RESET

def get_weather(city):
    # This URL fetches the weather in a format Python can read (JSON)
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        print(f"\n{Y}Fetching weather data for {city.title()}...{RS}")
        response = requests.get(url)
        data = response.json()
        
        # Pulling specific data from the complex "data" dictionary
        current = data['current_condition'][0]
        temp = current['temp_C']
        desc = current['weatherDesc'][0]['value']
        humidity = current['humidity']
        wind = current['windspeedKmph']
        
        print(f"\n{B}--- WEATHER IN {city.upper()} ---{RS}")
        print(f"{C}Temperature: {temp}°C{RS}")
        print(f"{G}Condition:   {desc}{RS}")
        print(f"{Y}Humidity:    {humidity}%{RS}")
        print(f"{B}Wind Speed:  {wind} km/h{RS}")
        
    except Exception as e:
        print(f"\n{B}Error: Could not find city '{city}' or server is down.{RS}")

while True:
    print(f"\n{B}--- GLOBAL WEATHER REPORTER ---{RS}")
    city = input("Enter a City Name (or 'exit'): ")
    
    if city.lower() == 'exit':
        print("Stay dry! Goodbye!")
        break
    
    if city.strip():
        get_weather(city)
    else:
        print("Please enter a valid city name.")
