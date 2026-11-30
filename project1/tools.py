from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%d/%m/%Y, %H:%M:%S")


#tools
Tools = [
    {
        "type":"function",
        "function" :{
            "name":"get_current_time",
            "description":"get current time and date in string",
            "parameters":{}
        }
    }
]

FUNTION_NAME_TO_FUNCTION = {
    "get_current_time": get_current_time
}