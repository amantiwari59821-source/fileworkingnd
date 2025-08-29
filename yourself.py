import pygame
import os
import time
import sys
import random
import http.server
import socketserver
import threading
import webbrowser
import shutil

# Pygame initialize karo
pygame.init()
pygame.mixer.init()

# Screen setup
width, height = 900, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("For My Love ❤️ - Made with Love")

# Colors
bg_color = (25, 25, 40)
text_color = (255, 182, 193)
highlight_color = (255, 105, 180)

# Font setup
title_font = pygame.font.SysFont("arial", 48, bold=True)
text_font = pygame.font.SysFont("arial", 28, bold=True)
message_font = pygame.font.SysFont("arial", 20)
small_font = pygame.font.SysFont("arial", 16)

# Messages har photo ke liye
messages = [
    "You're the most beautiful thing that ever happened to me ❤️",
    "Every moment with you is special 💖",
    "Your smile makes my day 😊",
    "I'm the luckiest person to have you 💕",
    "You mean the world to me 🌎",
    "I'll always love you! Forever and always 💑",
    "My heart belongs to you 💘",
    "You are my sunshine 🌞",
    "With you, every moment is magical ✨",
    "I fall for you more every day 💞"
]

# Load images from a folder
def load_images_from_folder(folder_path):
    images = []
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tga']
    
    if not os.path.exists(folder_path):
        print(f"Folder '{folder_path}' does not exist!")
        return images
    
    for filename in os.listdir(folder_path):
        if any(filename.lower().endswith(ext) for ext in valid_extensions):
            try:
                img_path = os.path.join(folder_path, filename)
                img = pygame.image.load(img_path)
                img = pygame.transform.scale(img, (700, 400))
                images.append(img)
                print(f"Loaded: {filename}")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
    
    return images

# Try to load music
def load_music(folder_path):
    music_files = []
    valid_extensions = ['.mp3', '.wav', '.ogg']
    
    if not os.path.exists(folder_path):
        return False
    
    for filename in os.listdir(folder_path):
        if any(filename.lower().endswith(ext) for ext in valid_extensions):
            music_files.append(os.path.join(folder_path, filename))
    
    if music_files:
        try:
            pygame.mixer.music.load(music_files[0])
            pygame.mixer.music.play(-1)  # Loop forever
            return True
        except:
            print("Could not play music file")
    
    return False

# Get the folder path from user
def get_folder_path():
    # TERA NAYA FOLDER PATH YAHAN DAL DIYA HAI
    your_folder_path = r"C:\Users\Ankesh\OneDrive\Desktop\PYTHON\pic"
    
    if os.path.exists(your_folder_path):
        return your_folder_path
    
    # Agar path galat hai toh current directory use karo
    return '.'

# Copy images for web version
def prepare_web_version(folder_path):
    # Create images folder if it doesn't exist
    if not os.path.exists('images'):
        os.makedirs('images')
    
    # Copy images to web folder
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tga']
    image_files = []
    
    if os.path.exists(folder_path):
        for filename in os.listdir(folder_path):
            if any(filename.lower().endswith(ext) for ext in valid_extensions):
                image_files.append(filename)
    
    # Copy first 10 images only
    for i, filename in enumerate(image_files[:10]):
        try:
            src_path = os.path.join(folder_path, filename)
            dest_path = os.path.join('images', f'img{i+1}.jpg')
            shutil.copy2(src_path, dest_path)
            print(f"Copied for web: {filename} -> img{i+1}.jpg")
        except Exception as e:
            print(f"Error copying {filename}: {e}")
    
    return min(len(image_files), 10)

# Create HTML file for web version
def create_html_file(image_count):
    html_content = f'''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>For My Love ❤️</title>
    <style>
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Arial', sans-serif;
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            color: white;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
        }}
        .container {{
            max-width: 800px;
            padding: 20px;
        }}
        h1 {{
            color: #ff6b6b;
            text-shadow: 0 0 15px rgba(255, 107, 107, 0.7);
            margin-bottom: 20px;
        }}
        .slideshow {{
            width: 100%;
            height: 400px;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 0 30px rgba(255, 105, 180, 0.6);
            border: 3px solid #ff69b4;
            margin: 20px 0;
            position: relative;
        }}
        .slideshow img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: opacity 1s ease-in-out;
        }}
        .message {{
            font-size: 1.2rem;
            margin: 20px 0;
            padding: 15px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            border-left: 4px solid #ff69b4;
            min-height: 60px;
        }}
        .footer {{
            margin-top: 30px;
            font-size: 0.9rem;
            color: rgba(255, 255, 255, 0.7);
        }}
        .heart {{
            color: #ff6b6b;
            font-size: 1.5rem;
            animation: pulse 1.5s infinite;
        }}
        @keyframes pulse {{
            0% {{ transform: scale(1); }}
            50% {{ transform: scale(1.3); }}
            100% {{ transform: scale(1); }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>For My Beautiful Girlfriend <span class="heart">❤️</span></h1>
        <div class="slideshow">
            <img src="images/img1.jpg" id="slideshow-image" alt="My Love">
        </div>
        <div class="message" id="message">You're the most beautiful thing that ever happened to me ❤️</div>
        <div class="footer">Made with ❤️ | Forever Yours</div>
    </div>

    <script>
        const messages = {messages};
        let currentIndex = 0;
        const totalImages = {image_count};
        
        function changeSlide() {{
            currentIndex = (currentIndex + 1) % totalImages;
            document.getElementById('message').textContent = messages[currentIndex % messages.length];
            document.getElementById('slideshow-image').src = `images/img${{currentIndex + 1}}.jpg?t=${{new Date().getTime()}}`;
        }}
        
        // Change slide every 5 seconds
        setInterval(changeSlide, 5000);
    </script>
</body>
</html>
    '''
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print("HTML file created: index.html")

# Start local server
def start_local_server():
    PORT = 8000
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Local server started at http://localhost:{PORT}")
        print("Yeh link GitHub pe deploy karne ke liye use kar sakte ho")
        print("Ya phir directly browser mein open kar sakte ho")
        webbrowser.open(f'http://localhost:{PORT}')
        httpd.serve_forever()

# Main function
def main():
    folder_path = get_folder_path()
    print(f"Using folder: {folder_path}")
    
    # Prepare web version
    image_count = prepare_web_version(folder_path)
    create_html_file(image_count)
    
    # Start local server in a separate thread
    server_thread = threading.Thread(target=start_local_server)
    server_thread.daemon = True
    server_thread.start()
    
    images = load_images_from_folder(folder_path)
    
    if not images:
        print("Koi images nahi mili! Kuch default banate hain...")
        # Create some default images
        images = []
        for i in range(6):
            img = pygame.Surface((700, 400))
            color = (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200))
            img.fill(color)
            
            # Add some text to the image
            font = pygame.font.SysFont("arial", 40, bold=True)
            text = font.render(f"Photo {i+1} Placeholder", True, (255, 255, 255))
            img.blit(text, (200, 180))
            
            # Add a heart to the placeholder
            heart_font = pygame.font.SysFont("arial", 70, bold=True)
            heart = heart_font.render("❤️", True, (255, 105, 180))
            img.blit(heart, (320, 100))
            
            images.append(img)
    
    # Try to load music
    music_loaded = load_music(folder_path)
    if not music_loaded:
        print("Koi music nahi mila! Online try karte hain...")
        try:
            # Try to load online music
            import urllib.request
            music_url = "https://cdn.pixabay.com/download/audio/2021/10/25/audio_172d7dec90.mp3"
            urllib.request.urlretrieve(music_url, "temp_music.mp3")
            pygame.mixer.music.load("temp_music.mp3")
            pygame.mixer.music.play(-1)
            print("Online music play ho raha hai! 🎵")
        except:
            print("Online music bhi load nahi ho paya")
    
    # Main loop variables
    current_index = 0
    last_change = time.time()
    slide_duration = 5  # 5 seconds per photo
    running = True
    paused = False
    
    # Hearts for background animation
    hearts = []
    for i in range(20):
        hearts.append({
            'x': random.randint(0, width),
            'y': random.randint(0, height),
            'size': random.randint(5, 20),
            'speed': random.uniform(0.5, 2.0)
        })
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_RIGHT:
                    current_index = (current_index + 1) % len(images)
                    last_change = time.time()
                elif event.key == pygame.K_LEFT:
                    current_index = (current_index - 1) % len(images)
                    last_change = time.time()
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_m:
                    # Music toggle
                    if pygame.mixer.music.get_busy():
                        pygame.mixer.music.pause()
                        print("Music paused")
                    else:
                        pygame.mixer.music.unpause()
                        print("Music playing")
                elif event.key == pygame.K_w:
                    # Open web version in browser
                    webbrowser.open('http://localhost:8000')
        
        # Screen ko clear karo
        screen.fill(bg_color)
        
        # Animated hearts in background
        for heart in hearts:
            heart['y'] -= heart['speed']
            if heart['y'] < -20:
                heart['y'] = height + 20
                heart['x'] = random.randint(0, width)
            
            heart_text = message_font.render("❤️", True, (random.randint(150, 255), 100, 150))
            screen.blit(heart_text, (heart['x'], heart['y']))
        
        # Title draw karo
        title = title_font.render("For My Beautiful Girlfriend", True, highlight_color)
        screen.blit(title, (width//2 - title.get_width()//2, 20))
        
        # Heart draw karo
        heart = text_font.render("❤️", True, highlight_color)
        screen.blit(heart, (width//2 - heart.get_width()//2, 80))
        
        # Photo display karo with border
        if images:
            pygame.draw.rect(screen, highlight_color, (width//2 - 355, 125, 710, 410), 5, border_radius=10)
            screen.blit(images[current_index], (width//2 - 350, 130))
        
        # Message display karo
        if current_index < len(messages):
            message = text_font.render(messages[current_index], True, text_color)
            screen.blit(message, (width//2 - message.get_width()//2, 550))
        
        # Controls display karo
        controls = message_font.render("←→: Navigate | Space: Pause | M: Music | W: Web Version | ESC: Exit", True, (200, 200, 200))
        screen.blit(controls, (width//2 - controls.get_width()//2, height - 60))
        
        # Local server link display karo
        server_text = small_font.render("Web Version: http://localhost:8000 (Press W to open)", True, (150, 255, 150))
        screen.blit(server_text, (width//2 - server_text.get_width()//2, height - 30))
        
        # Photo counter display karo
        counter = message_font.render(f"Photo {current_index + 1} of {len(images)}", True, (200, 200, 200))
        screen.blit(counter, (width//2 - counter.get_width()//2, 500))
        
        # Paused status display karo
        if paused:
            pause_text = text_font.render("PAUSED", True, (255, 0, 0))
            screen.blit(pause_text, (width//2 - pause_text.get_width()//2, height//2 - 20))
        else:
            # Automatic slide change
            if time.time() - last_change > slide_duration:
                current_index = (current_index + 1) % len(images)
                last_change = time.time()
        
        # Pygame display update karo
        pygame.display.flip()
        pygame.time.delay(50)
    
    # Pygame quit karo
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()