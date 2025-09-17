import speech_recognition as sr
import pygame
import threading

# --- Setup ---
pygame.init()
WIN = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Voice Recognition")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# --- UI Elements ---
listen_button = pygame.Rect((150, 150, 200, 60))
font = pygame.font.SysFont('Arial', 25)
small_font = pygame.font.SysFont('Arial', 20)

# --- State Variables ---
listening = False
recognized_text = ""
button_text = "Click to Listen"

def listen_and_recognize():
    global listening, recognized_text, button_text
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        button_text = "Listening..."
        
        try:
            # Adjust for ambient noise and listen
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

            button_text = "Processing..."
            print("Recognizing...")
            
            text = r.recognize_google(audio)
            recognized_text = f"You said: {text}"
            print(recognized_text)
            
        except sr.WaitTimeoutError:
            recognized_text = "No speech detected. Please try again."
        except sr.UnknownValueError:
            recognized_text = "Could not understand audio."
        except sr.RequestError as e:
            recognized_text = f"API error; {e}"
        finally:
            listening = False
            button_text = "Click to Listen"

def draw_window():
    WIN.fill(BLACK)

    pygame.draw.rect(WIN, RED, listen_button)

    text_surface = font.render(button_text, True, WHITE)
    text_rect = text_surface.get_rect(center=listen_button.center)
    WIN.blit(text_surface, text_rect)

    if recognized_text:
        result_surface = small_font.render(recognized_text, True, WHITE)
        result_rect = result_surface.get_rect(center=(250, 300))
        WIN.blit(result_surface, result_rect)
        
    pygame.display.update()


run = True
while run:
    draw_window()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if listen_button.collidepoint(event.pos) and not listening:
                listening = True
                recognized_text = ""
                listen_thread = threading.Thread(target=listen_and_recognize)
                listen_thread.start()

pygame.quit()