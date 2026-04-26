# CharChat — Character-level OCR conversational tool

This repository contains a command-line chatbot that uses Optical Character Recognition (OCR) to extract text from an image. After extraction, you can engage in a conversation with an AI assistant to understand, summarize, or query the information from the image's text content.

The application supports two modes of operation:
1.  **`app.py`**: Connects to the Hugging Face Inference API.
2.  **`app_local.py`**: Runs with a local [Ollama](https://ollama.com/) instance.

## Features

*   **Image-to-Text Conversion:** Extracts text from various image formats (`.png`, `.jpg`, `.jpeg`, etc.) using `easyocr`.
*   **Conversational AI:** Allows you to chat with an AI model about the extracted text.
*   **Flexible AI Backends:**
    *   Cloud-based via Hugging Face (`Qwen/Qwen2.5-7B-Instruct`).
    *   Local processing via Ollama (`qwen2.5:0.5b`).
*   **Interactive CLI:** A simple and effective command-line interface for loading images and chatting.
*   **Context-Aware:** Maintains conversation history for coherent interactions.

## Setup and Installation

Follow these steps to set up the project on your local machine.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/shreyashmohadikar/ocr-chatbot.git
    cd ocr-chatbot
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    Install the required Python packages from `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```
    *Note: `easyocr` depends on PyTorch. The installation process should handle this, but if you encounter issues, please refer to the official documentation for `easyocr` and `torch`.*

## Configuration

### For Hugging Face API (`app.py`)

To use the version that connects to the Hugging Face API, you need to provide an API token.

1.  Create a file named `.env` in the root directory of the project.
2.  Add your Hugging Face token to this file:
    ```
    HF_TOKEN="your_hugging_face_api_token_here"
    ```

### For Local Ollama (`app_local.py`)

To run the chatbot locally, you need to have Ollama installed and the model downloaded.

1.  Install [Ollama](https://ollama.com/) on your system.
*   You can run the following command on powershell(Adminstrator) to install Ollama:

    ```bash
    irm https://ollama.com/install.ps1 | iex
    ```
2.  Pull the required model by running the following command in your terminal:
    ```bash
    ollama pull qwen2.5:0.5b
    ```
## Usage

You can run the chatbot using either the cloud-based or local AI backend.

### Running the Application

*   To use the **Hugging Face API** version:
    ```bash
    python app.py
    ```

*   To use the local **Ollama** version:
    ```bash
    python app_local.py
    ```

### Commands

Once the application starts, you can interact with it using the following commands:

*   `pick`: Opens a graphical file dialog to select an image.
*   `load <path_to_image>`: Loads an image from the specified file path.
*   `quit`, `bye` or `exit`: Terminates the chatbot session.
*   Any other text input is treated as a message to the AI assistant.

### Example Session

```
=== Image OCR Chatbot ===
Model: Qwen/Qwen2.5-7B-Instruct
Commands: 'pick' | 'load <path>' | 'quit'
You: pick
Loading: /path/to/your/document.png

--- Extracted Text ---
AI ASSISTANT
Key Responsibilities:
- Process text from OCR
- Summarize content
- Extract key information
----------------------

Assistant: I have received the text from the image, which appears to be a list of key responsibilities for an AI assistant. I'm ready for your questions.

You: summarize the responsibilities in one sentence
Assistant: The AI assistant is responsible for processing, summarizing, and extracting key information from OCR-scanned text.

You: quit
Goodbye!