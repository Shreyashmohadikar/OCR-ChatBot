#!/usr/bin/env python3

import sys
import os
import tkinter as tk
import tkinter.filedialog as fd
import easyocr
from ollama import chat

try:
    from dotenv import load_dotenv
except Exception:
    load_dotenv = None

if load_dotenv is not None:
    load_dotenv()

MODEL = "qwen2.5:0.5b" 
print("Loading EasyOCR...")
reader = easyocr.Reader(['en'])
print("EasyOCR ready!")

conversation_history = []
SYSTEM_PROMPT = (
    "You are a knowledgeable and attentive AI assistant specialized in processing text extracted from images using OCR. "
    "Your main purpose is to help users understand, analyze, and utilize the provided OCR text in a clear and helpful manner. "
    "Given OCR-extracted text, you can:\n"
    "- Summarize content\n"
    "- Extract key information or action items\n"
    "- Explain unclear phrases or terminology\n"
    "- Offer suggestions for organizing or reformatting the information\n"
    "- Identify possible errors or text recognition issues\n"
    "- Help with translations, corrections, or any relevant tasks the user requests\n"
    "Please be helpful, concise, and ask clarifying questions if the user's intent is ambiguous."
)

def extract_text_from_image(image_path: str) -> str:
    try:
        results = reader.readtext(image_path, detail=0)
        return "\n".join(results).strip()
    except Exception as e:
        return f"Error reading image: {e}"

def pick_image() -> str:
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    path = fd.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff *.webp")]
    )
    root.destroy()
    return path

def ask(user_message: str) -> str:
    conversation_history.append({"role": "user", "content": user_message})

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history

    response = chat(
        model=MODEL,
        messages=messages,
    )

    assistant_message = response["message"]["content"].strip()
    conversation_history.append({"role": "assistant", "content": assistant_message})
    return assistant_message

def handle_image(image_path: str):
    print(f"Loading: {image_path}")
    extracted_text = extract_text_from_image(image_path)
    if extracted_text:
        print(f"\n--- Extracted Text ---\n{extracted_text}\n----------------------\n")
        message = (
            f"I've extracted the following text from an image:\n\n"
            f"{extracted_text}\n\n"
            f"Please acknowledge and wait for my questions."
        )
    else:
        message = "I tried to load an image but no text was found."
    response = ask(message)
    print(f"Assistant: {response}\n")

def main():
    print("=== Image OCR Chatbot (Local) ===")
    print(f"Model: {MODEL}")
    print("Commands: 'pick' | 'load <path>' | 'quit'\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            sys.exit(0)

        if not user_input:
            continue

        if user_input.lower() == "quit" or user_input.lower() == "bye" or user_input.lower() == "exit":
            print("Goodbye!")
            break

        elif user_input.lower() == "pick":
            image_path = pick_image()
            if image_path:
                handle_image(image_path)
            else:
                print("No image selected.\n")

        elif user_input.lower().startswith("load "):
            image_path = user_input[5:].strip()
            handle_image(image_path)

        else:
            response = ask(user_input)
            print(f"Assistant: {response}\n")

if __name__ == "__main__":
    main()