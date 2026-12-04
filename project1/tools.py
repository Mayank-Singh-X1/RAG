from datetime import datetime
import requests
import json
from Utilities.utilities import log

def get_current_time():
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    return response.text

def get_user_city():
    return "mumbai"

#run tool
def runTool(tool_call):
    func_name = tool_call.function.name
    func_args = json.loads(tool_call.function.arguments or "{}")
    log(f"Function name: {func_name}")
    log(f"Function args: {func_args}")

    tool_function = FUNCTION_NAME_TO_FUNCTION.get(func_name)
    result = tool_function(**func_args)
    log(f"  ->{result}")
    return result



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
    },

    {
        "type":"function",
        "function":{
            "name":"get_user_city",
            "description": "Returns the user's current city. Takes no arguments. Call this whenever the user asks about their city or asks for local information without specifying a city.",
            "parameters":{}
        }
    }
]

FUNCTION_NAME_TO_FUNCTION = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city": get_user_city
}