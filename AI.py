#input code: pip install SpeechRecognition pyaudio
#input code: pip install openai
#input code: pip install --upgrade openai
#API key AI code: AIzaSyDder55I0LmXJ_M516mAOUEi9UWFVE2uTE


import pygame
import sys
import datetime
import os
import threading
import speech_recognition as sr
import google.generativeai as genai
from pygame.locals import *

# Initialize Pygame
pygame.init()

# Google Gemini API Configuration - NHẬP API KEY CỦA BẠN VÀO ĐÂY
# Bạn cần truy cập Google AI Studio (aistudio.google.com/app/apikey) để tạo API key của riêng mình.
GEMINI_API_KEY = "AIzaSyDder55I0LmXJ_M516mAOUEi9UWFVE2uTE" # <--- THAY THẾ CHUỖI NÀY BẰNG API KEY THỰC TẾ CỦA BẠN

# Khởi tạo client Gemini
client = None
api_initialized = False

# Kiểm tra nếu API key đã được cung cấp và không phải là placeholder
if GEMINI_API_KEY and GEMINI_API_KEY != "AIzaSyDder55I0LmXJ_M516mAOUEi9UWFVE2uTE":
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        # Sử dụng model Gemini mới nhất
        model = genai.GenerativeModel('gemini-1.5-flash')
        client = model
        api_initialized = True
        print("Gemini API initialized successfully")
    except Exception as e:
        print(f"Gemini API initialization failed: {e}")
        client = None
        api_initialized = False
else:
    print("Please set your Gemini API key in the GEMINI_API_KEY variable.")
    api_initialized = False

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_BLUE = (173, 216, 230)
DARK_BLUE = (0, 0, 139)
LIGHT_GREEN = (144, 238, 144)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
LIGHT_PURPLE = (216, 191, 216)

# Window settings
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Chat - Gemini Conversation Assistant")

# Fonts
try:
    font = pygame.font.SysFont('segoeui', 16)
    title_font = pygame.font.SysFont('segoeui', 24, bold=True)
    icon_font = pygame.font.SysFont('segoeui', 20)
except:
    font = pygame.font.SysFont('Arial', 16)
    title_font = pygame.font.SysFont('Arial', 24, bold=True)
    icon_font = pygame.font.SysFont('Arial', 20)

# Global variables
input_text = ""
chat_history = []
ai_name = "Gemini Assistant"
user_name = "You"
is_listening = False
recognition_result = ""
recognition_error = ""
is_ai_thinking = False
api_available = api_initialized

# Icons - Sử dụng ký tự Unicode để hiển thị đúng
ICONS = {
    "ai": "🤖",    # Gemini icon
    "user": "👤",  # User icon
    "system": "⚙️", # System icon
    "send": "➤",   # Send icon
    "mic": "🎤",   # Microphone icon
    "mic_active": "🔴",  # Recording icon
    "save": "💾",  # Save icon
    "thinking": "⏳", # Thinking icon
    "error": "❌", # Error icon
    "success": "✅", # Success icon
    "warning": "⚠️", # Warning icon
    "online": "🟢", # Online status
    "offline": "🔴" # Offline status
}

# Initialize speech recognition
try:
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source)
    mic_available = True
except:
    mic_available = False
    print("Microphone not available")

def get_gemini_response(user_input):
    """Get response from Google Gemini API"""
    global api_available
    
    # Check if API is configured
    if not client or GEMINI_API_KEY == "YOUR_GEMINI_API_KEY_HERE":
        api_available = False
        return "❌ API key not configured. Please set your Gemini API key in the code."
    
    try:
        # Tạo prompt với lịch sử chat để duy trì ngữ cảnh
        prompt = f"""
        Bạn là một trợ lý AI hữu ích, thân thiện chuyên về giáo dục và học tập. 
        Hãy trả lời câu hỏi sau một cách chi tiết, dễ hiểu, phù hợp cho mục đích học tập:
        
        {user_input}
        """
        
        # Gửi request đến Gemini API
        response = client.generate_content(prompt)
        
        # Kiểm tra và xử lý response
        if response and response.text:
            api_available = True
            return response.text.strip()
        else:
            api_available = False
            return "❌ Không nhận được phản hồi từ Gemini. Vui lòng thử lại."
    
    except Exception as e:
        api_available = False
        error_msg = str(e)
        
        # Handle specific error cases
        if "quota" in error_msg.lower():
            return "❌ Đã hết hạn ngạc API. Vui lòng kiểm tra lại quota của bạn."
        elif "permission" in error_msg.lower() or "invalid" in error_msg.lower():
            return "❌ Lỗi xác thực. Vui lòng kiểm tra lại API key."
        elif "rate limit" in error_msg.lower():
            return "⏰ Vượt quá giới hạn request. Vui lòng thử lại sau."
        else:
            return f"❌ Lỗi API: {error_msg}"

def recognize_speech():
    """Speech recognition in Vietnamese"""
    global is_listening, recognition_result, recognition_error, input_text
    
    try:
        with microphone as source:
            recognition_error = "🎤 Đang nghe... Hãy nói ngay bây giờ!"
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        
        text = recognizer.recognize_google(audio, language="vi-VN")
        recognition_result = f"✅ Đã nhận diện: {text}"
        input_text = text
        
    except sr.WaitTimeoutError:
        recognition_error = "⏰ Không phát hiện giọng nói. Vui lòng thử lại!"
    except sr.UnknownValueError:
        recognition_error = "❌ Không thể nhận diện giọng nói. Hãy nói rõ ràng hơn!"
    except Exception as e:
        recognition_error = f"❌ Lỗi: {str(e)}"
    finally:
        is_listening = False

def start_speech_recognition():
    """Start speech recognition"""
    global is_listening, recognition_error
    if not is_listening and mic_available:
        is_listening = True
        recognition_error = ""
        thread = threading.Thread(target=recognize_speech)
        thread.daemon = True
        thread.start()
    elif not mic_available:
        recognition_error = "❌ Microphone không khả dụng"

def send_message():
    """Send message to AI"""
    global input_text, is_ai_thinking
    
    if input_text.strip():
        chat_history.append({
            "sender": "user",
            "text": input_text
        })
        
        is_ai_thinking = True
        
        def ai_thread():
            global is_ai_thinking
            try:
                response = get_gemini_response(input_text)
                chat_history.append({
                    "sender": "ai",
                    "text": response
                })
            except Exception as e:
                chat_history.append({
                    "sender": "ai",
                    "text": f"❌ Lỗi: {str(e)}"
                })
            finally:
                is_ai_thinking = False
        
        threading.Thread(target=ai_thread, daemon=True).start()
        input_text = ""

def draw_button(x, y, width, height, color, text, icon=None):
    """Draw a button with optional icon"""
    pygame.draw.rect(screen, color, (x, y, width, height), 0, 10)
    pygame.draw.rect(screen, BLACK, (x, y, width, height), 2, 10)
    
    if icon:
        icon_surface = icon_font.render(icon, True, BLACK if color == LIGHT_GREEN else WHITE)
        screen.blit(icon_surface, (x + 10, y + height//2 - 10))
        text_x = x + 40
    else:
        text_x = x + 10
    
    text_surface = font.render(text, True, BLACK if color == LIGHT_GREEN else WHITE)
    screen.blit(text_surface, (text_x, y + height//2 - 8))
    
    return pygame.Rect(x, y, width, height)

def draw_chat_window():
    """Draw the chat interface"""
    # Background
    screen.fill(LIGHT_BLUE)
    
    # Header
    pygame.draw.rect(screen, DARK_BLUE, (0, 0, WIDTH, 60))
    title = title_font.render("💬 AI Chat - Gemini Conversation Assistant", True, WHITE)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 15))
    
    # Status bar
    pygame.draw.rect(screen, LIGHT_PURPLE, (0, HEIGHT-40, WIDTH, 40))
    status_text = f"{ICONS['online'] if api_available else ICONS['offline']} Gemini: {'SẴN SÀNG' if api_available else 'LỖI'} | {ICONS['mic']} Micro: {'SẴN SÀNG' if mic_available else 'LỖI'}"
    status_surface = font.render(status_text, True, BLACK)
    screen.blit(status_surface, (20, HEIGHT-25))
    
    # Chat container
    pygame.draw.rect(screen, WHITE, (20, 70, WIDTH-40, HEIGHT-160), 0, 15)
    pygame.draw.rect(screen, DARK_BLUE, (20, 70, WIDTH-40, HEIGHT-160), 2, 15)
    
    # Input area
    pygame.draw.rect(screen, LIGHT_BLUE, (20, HEIGHT-80, WIDTH-240, 40), 0, 10)
    pygame.draw.rect(screen, DARK_BLUE, (20, HEIGHT-80, WIDTH-240, 40), 2, 10)
    
    # Draw buttons
    buttons = {}
    buttons['send'] = draw_button(WIDTH-210, HEIGHT-80, 90, 40, GREEN, "Gửi", ICONS['send'])
    buttons['mic'] = draw_button(WIDTH-110, HEIGHT-80, 90, 40, RED if is_listening else LIGHT_GREEN, "Nói", ICONS['mic_active'] if is_listening else ICONS['mic'])
    buttons['save'] = draw_button(20, HEIGHT-130, 100, 40, ORANGE, "Lưu", ICONS['save'])
    
    # Input text
    input_surface = font.render(input_text, True, BLACK)
    screen.blit(input_surface, (30, HEIGHT-70))
    
    # Status messages
    if recognition_error:
        error_surface = font.render(recognition_error, True, RED)
        screen.blit(error_surface, (30, HEIGHT-110))
    
    if recognition_result:
        result_surface = font.render(recognition_result, True, GREEN)
        screen.blit(result_surface, (30, HEIGHT-130))
    
    if is_ai_thinking:
        thinking_surface = font.render(f"{ICONS['thinking']} AI đang suy nghĩ...", True, ORANGE)
        screen.blit(thinking_surface, (WIDTH//2 - thinking_surface.get_width()//2, HEIGHT-110))
    
    # API key reminder
    if GEMINI_API_KEY == "YOUR_GEMINI_API_KEY_HERE" or not GEMINI_API_KEY:
        warning_text = "⚠️ Vui lòng thiết lập Gemini API key trong code!"
        warning_surface = font.render(warning_text, True, RED)
        screen.blit(warning_surface, (WIDTH//2 - warning_surface.get_width()//2, 40))
    elif not api_available:
        warning_text = "⚠️ Lỗi kết nối Gemini API - Vui lòng kiểm tra API key hoặc kết nối mạng"
        warning_surface = font.render(warning_text, True, ORANGE)
        screen.blit(warning_surface, (WIDTH//2 - warning_surface.get_width()//2, 40))
    
    # Chat messages
    y_offset = 80
    for message in chat_history[-15:]:
        if message["sender"] == "user":
            icon = ICONS['user']
            color = DARK_BLUE
            prefix = f"{icon} "
        elif message["sender"] == "ai":
            icon = ICONS['ai']
            color = BLACK
            prefix = f"{icon} "
        else:
            icon = ICONS['system']
            color = RED
            prefix = f"{icon} "
        
        # Wrap text
        lines = []
        current_line = ""
        words = message["text"].split()
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if font.size(prefix + test_line)[0] < WIDTH - 80:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        
        # Draw message
        for i, line_text in enumerate(lines):
            if i == 0:
                text_surface = font.render(prefix + line_text, True, color)
            else:
                text_surface = font.render("  " + line_text, True, color)
            screen.blit(text_surface, (40, y_offset))
            y_offset += 22
        y_offset += 8

def save_chat_history():
    """Save chat history to file"""
    if not os.path.exists("chats"):
        os.makedirs("chats")
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"chats/chat_{timestamp}.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Lịch sử chat - {timestamp}\n")
        f.write("=" * 50 + "\n\n")
        for msg in chat_history:
            sender = user_name if msg["sender"] == "user" else ai_name if msg["sender"] == "ai" else "Hệ thống"
            f.write(f"{sender}: {msg['text']}\n")
    
    chat_history.append({
        "sender": "system",
        "text": f"{ICONS['success']} Đã lưu chat vào: {filename}"
    })

def main():
    global input_text
    
    # Welcome message
    chat_history.append({
        "sender": "ai", 
        "text": "🤖 Xin chào! Tôi là trợ lý Gemini AI. Tôi có thể giúp bạn học tập và trả lời các câu hỏi về mọi chủ đề. Hãy hỏi tôi bất cứ điều gì!"
    })
    
    clock = pygame.time.Clock()
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            
            elif event.type == KEYDOWN:
                if event.key == K_RETURN:
                    send_message()
                elif event.key == K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    if len(input_text) < 250:
                        input_text += event.unicode
            
            elif event.type == MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                buttons = {
                    'send': pygame.Rect(WIDTH-210, HEIGHT-80, 90, 40),
                    'mic': pygame.Rect(WIDTH-110, HEIGHT-80, 90, 40),
                    'save': pygame.Rect(20, HEIGHT-130, 100, 40)
                }
                
                if buttons['send'].collidepoint(pos):
                    send_message()
                elif buttons['mic'].collidepoint(pos):
                    start_speech_recognition()
                elif buttons['save'].collidepoint(pos):
                    save_chat_history()
        
        draw_chat_window()
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()