# Pioneer Clicker, Step 4: Buy an Upgrade
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 3.

import os
import pygame
from PIL import Image

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'tree.jpg' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Christmas Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load the tree picture and the present logo (the upgrade button).
# The tree's file is 535 x 466 pixels, too big for the window, so we shrink it.
click_img = pygame.image.load("tree.jpg")
logo_img = pygame.image.load("present.jpg")   
click_img = pygame.transform.scale(click_img, (300, 261))
logo_img = pygame.transform.scale(logo_img, (200, 100))

# Extract every frame from the GIF and scale it to cover the whole window.
snow_frames = []
snow_gif = Image.open("snow.gif")
for frame_number in range(snow_gif.n_frames):
    snow_gif.seek(frame_number)
    frame = snow_gif.convert("RGBA")
    frame = frame.resize((600, 700), Image.Resampling.LANCZOS)
    snow_frames.append(pygame.image.frombuffer(frame.tobytes(), frame.size, "RGBA"))

snow_frame_index = 0
snow_frame_time = 0
snow_frame_duration = 50  # milliseconds per frame (the GIF uses 50 ms)

back_music = pygame.mixer.Sound("christmasmusic.mp3")  # Load the background music
back_music.set_volume(0.5)  # Set the volume to 50%
back_music.play(-1)  # Play the background music on loop

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 30))    # The tree sits near the top
logo_rect = logo_img.get_rect(topleft=(180, 540))     # NEW: logo sits below the text

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 10    # How much the next upgrade costs                     # NEW

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".S
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Did the player click on the tree?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points

            # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(event.pos) and score >= cost:   # NEW
                score = score - cost         # NEW: pay the cost
                ppc = ppc + 1
                cost = int(cost * 1.2)                # NEW: each click is now worth one more point
                pygame.mixer.Sound("jingle.mp3").play()  # Play a sound effect when the upgrade is purchased

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((0, 0, 0))             # Black. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Presents: {score}", True, (255, 255, 255)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (255, 255, 255)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (255, 255, 255)), (200, 460))   # NEW

    # The Store logo is the upgrade button.
    screen.blit(logo_img, logo_rect)                                 # NEW

    # Draw the currently active GIF frame over the entire 600 x 700 screen.
    screen.blit(snow_frames[snow_frame_index], (0, 0))

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    elapsed = clock.tick(60)
    snow_frame_time += elapsed
    if snow_frame_time >= snow_frame_duration:
        snow_frame_time -= snow_frame_duration
        snow_frame_index = (snow_frame_index + 1) % len(snow_frames)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 4 -----