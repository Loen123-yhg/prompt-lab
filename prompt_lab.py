import json
import os
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI


def ask_text(prompt_text, default_value=""):
    try:
        user_input = input(prompt_text).strip()
    except EOFError:
        return default_value

    return user_input or default_value


def ask_float(prompt_text, default_value):
    user_input = ask_text(f"{prompt_text} (default {default_value}): ")

    if not user_input:
        return default_value

    try:
        return float(user_input)
    except ValueError:
        print(f"Invalid number. Use default value: {default_value}")
        return default_value


def ask_int(prompt_text, default_value):
    user_input = ask_text(f"{prompt_text} (default {default_value}): ")

    if not user_input:
        return default_value

    try:
        return int(user_input)
    except ValueError:
        print(f"Invalid integer. Use default value: {default_value}")
        return default_value


def call_llm(system_prompt, user_prompt, model, temperature, top_p, max_output_tokens):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("Missing OPENAI_API_KEY. Please create a .env file first.")

    client = OpenAI(api_key=api_key)

    messages = [
        {
            "role": "system",
            "content": system_prompt,
        },
        {
            "role": "user",
            "content": user_prompt,
        },
    ]

    response = client.responses.create(
        model=model,
        input=messages,
        temperature=temperature,
        top_p=top_p,
        max_output_tokens=max_output_tokens,
    )

    return response.output_text


def save_experiment(record, file_path="experiments.jsonl"):
    with open(file_path, "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")


def main():
    load_dotenv()

    print("Prompt Lab started.")
    print("Press Enter to use the default value shown in parentheses.\n")

    model = ask_text("Model (default gpt-4.1-mini): ", "gpt-4.1-mini")
    system_prompt = ask_text("System prompt: ")
    user_prompt = ask_text("User prompt: ")

    if not system_prompt:
        system_prompt = "You are a clear and patient AI application development tutor. Answer in Chinese."

    if not user_prompt:
        print("User prompt cannot be empty.")
        return

    temperature = ask_float("Temperature", 0.7)
    top_p = ask_float("Top_p", 1.0)
    max_output_tokens = ask_int("Max output tokens", 500)

    try:
        answer = call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            model=model,
            temperature=temperature,
            top_p=top_p,
            max_output_tokens=max_output_tokens,
        )
    except Exception as error:
        print(f"API call failed: {error}")
        return

    record = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "model": model,
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "temperature": temperature,
        "top_p": top_p,
        "max_output_tokens": max_output_tokens,
        "answer": answer,
    }

    save_experiment(record)

    print("\n--- Answer ---")
    print(answer)
    print("\nSaved to experiments.jsonl")


if __name__ == "__main__":
    main()
