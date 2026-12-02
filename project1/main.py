
from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import Tools, FUNCTION_NAME_TO_FUNCTION
import json

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = [{"role": "system", "content": "Give answers in 50 words."}] 

while True:

    user_input = input("User: ")
    if user_input.lower() in ["exit", "bye"]:
        break
    messages.append({
        "role": "user",
        "content": user_input
    })


    # Handle tool calls
    while True:

        response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        tools=Tools,
        )

        msg = response.choices[0].message

        if not msg.tool_calls:
            break

        messages.append(msg)

        for tool_call in msg.tool_calls:

            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments or "{}")

            tool_function = FUNCTION_NAME_TO_FUNCTION.get(func_name)
            result = tool_function(**func_args)

            # Send tool result back to LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })


    # Store final assistant response
    messages.append({
        "role": "assistant",
        "content": msg.content
    })

    print("Assistant:", msg.content)
    print("----------------------------------------")
