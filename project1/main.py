from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


client  = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)

meassages = []
while True:
    user_input =  input("User : ")

    if user_input.lower() in ["exit", "bye"]:
        break
    meassages.append({"role":"user", "content":user_input})

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=meassages
    )
    meassages.append({"role":"assistant", "content": response.choices[0].message.content})

    # print(response)
    print(response.choices[0].message.content)
    print("------------------------------------------------------") 

