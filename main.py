import argparse
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from call_function import *
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found, check environment variables")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    generate_content(client, messages, args.verbose)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if response.usage is None:
        raise RuntimeError("Failed API request, check usage in OpenRouter")

    if verbose:
        print(f"User prompt: {messages[0]['content']}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print()

    message = response.choices[0].message
    if not message.tool_calls:
        print(response.choices[0].message.content)
        sys.exit(0)

    for tool_call in message.tool_calls:
        if tool_call.type == "function":
            result_message = call_function(tool_call, verbose)
            if not result_message["content"]:
                raise RuntimeError("content missing from call_function")
            if verbose:
                print(f"-> {result_message['content']}")


if __name__ == "__main__":
    main()
