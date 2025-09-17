# Simple Speech Recognition GUI

This project uses the microphone to capture speech and converts it into text. It features a simple graphical user interface (GUI) built with Pygame.

## Project Structure

- **`SpeechRecognition.py`**: The main and only script for the application. It handles the GUI, event processing, and calls the speech recognition service.

## Requirements

The script requires the following Python libraries:

- `pygame`
- `SpeechRecognition`
- `PyAudio` (a dependency for `SpeechRecognition` to access the microphone)

You can install them by running:

```bash
pip install pygame SpeechRecognition PyAudio
```

## How to Run it

1.  **Run the script from the terminal:**
    Navigate to the project's directory and execute the script.

    ```bash
    python SpeechRecognition.py
    ```

2.  **Use the application:**
    Click the "Click to Listen" button. The application will listen for a few seconds, process your speech, and then display the recognized text on the screen.
