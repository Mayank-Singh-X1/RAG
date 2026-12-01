from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    return response.text

#tools
Tools = [
    {
        "type":"function",
        "function" :{
            "name":"get_current_time",
            "description":"get current time and date in string",
            "parameters":{}
        }
    },

    {
        "type":"function",
        "function":{
            "name":"get_city_weather",
            "description":"get current weather of a city",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"city name"
                    }
                },
                "required":["city"]
            }
        }
    }
]

FUNCTION_NAME_TO_FUNCTION = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather
}