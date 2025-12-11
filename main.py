import os
import pygame
from os.path import join


# display score function
def display_score():
    current_time = pygame.time.get_ticks() - start_time
    score_surf = test_font.render(f"Score: {current_time//1000}", False, (64, 64, 64))
    score_rect = score_surf.get_rect(topleft=(10, 10))
    screen.blit(score_surf, score_rect)
    

pygame.init()

screen = pygame.display.set_mode((704, 525))
WIDTH, HEIGHT = 704, 525
FPS = 60
SPEED = 300  

# setup display
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platformer Game")
clock = pygame.time.Clock()
test_font = pygame.font.Font(None, 74)
start_time = 0
midi_music = pygame.mixer.Sound("Assets/Audio/midi.wav")

# display score function
def display_score():
    current_time = pygame.time.get_ticks() - start_time
    score_surf = test_font.render(f"Time: {current_time//1000}", False, (64, 64, 64))
    score_rect = score_surf.get_rect(topleft=(10, 10))
    screen.blit(score_surf, score_rect)


# Load Assets
forest_surf = pygame.image.load("Assets/Background/forest1.png")

# ground
ground_surf = pygame.image.load("Assets/Background/ground1.png")
ground_rect = ground_surf.get_rect(topleft=(0,375   ))

# score display
score_surf = test_font.render("Time:", True, (64, 64, 64))
score_rect = score_surf.get_rect(topleft=(10, 10))

# slime enemy character
slime_surf = pygame.image.load("Assets/Player/slime1.png")
slime_rect = slime_surf.get_rect(bottomright=(0, 375))


# player character frames for animation
player_frames = [
    pygame.image.load("Assets/Player/WalkingSam1.png").convert_alpha(),
    pygame.image.load("Assets/Player/WalkingSam2.png").convert_alpha(),
    pygame.image.load("Assets/Player/WalkingSam3.png").convert_alpha(),
    pygame.image.load("Assets/Player/WalkingSam4.png").convert_alpha()
]

player_index = 0
player_surf = player_frames[player_index]
player_rect = player_surf.get_rect(midbottom=(80, 383))

animation_timer = 0
animation_speed = 0.12


# Main game loop
def main():

    global start_time
    global animation_timer, player_index, player_surf
    
    game_active = True
    isJumping = False
    gravity = 0
    running = True

    midi_music.play(loops=-1)
    music_playing = True
    

    while running:
        dt = clock.tick(FPS) / 1000.0  # seconds since last frame

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        if event.type == pygame.KEYDOWN:
            game_active = True
            slime_rect.left = WIDTH
            start_time = pygame.time.get_ticks()
            midi_music.stop()          
            midi_music.play(loops=-1) 
            music_playing = True
            player_rect.midbottom = (80, 383)
            
            

       # Get the current state of all keyboard buttons
        keys = pygame.key.get_pressed()


       # Handle jumping
        if isJumping == False:
            if keys[pygame.K_SPACE] and player_rect.bottom == ground_rect.top:
                isJumping = True

        if isJumping:
            F = (1/2)*4*gravity*2
            player_rect.y -= F
            gravity -= 1

            if gravity < 0:
                isJumping = False
                gravity = 10

        # Handle left and right movement
        if keys[pygame.K_a]:
            player_rect.x -= SPEED * dt
        if keys[pygame.K_d]:
            player_rect.x += SPEED * dt

        moving = False

        if keys[pygame.K_a] or keys[pygame.K_d]:
            moving = True
        
        if moving:
            animation_timer += dt
            if animation_timer >= animation_speed:
                animation_timer = 0
                player_index += 1
                if player_index >= len(player_frames):
                    player_index = 0
                player_surf = player_frames[player_index]
        else:
            player_index = 0
            player_surf = player_frames[player_index]

        # Apply gravity
        player_rect.bottom += gravity

        # Collision with ground
        collide = pygame.Rect.colliderect(player_rect, ground_rect)
        if collide:
            player_rect.bottom = ground_rect.top
        

        if game_active:
          # draw background first, then player (so player is visible)
          screen.blit(forest_surf, (0, 0))
          screen.blit(ground_surf,(0, 375))
          slime_rect.x -= 4
          if slime_rect.right < 0:
              slime_rect.left = WIDTH
          screen.blit(slime_surf,(slime_rect))
          screen.blit(player_surf,(player_rect))
          
          
         
          display_score()

          # collision detection
          if player_rect.colliderect(slime_rect):
            print("Collision detected!")

        # game over condition
          if slime_rect.colliderect(player_rect):
            game_active = False
            # stop music on game over
            if music_playing:
              midi_music.stop()      
              music_playing = False
            
        # game over screen
        else:
            screen.fill("Black")
            font = pygame.font.Font(None, 74)
            text = font.render("Game Over", True, "White")
            text_rect = text.get_rect(center=(WIDTH / 2, HEIGHT / 2))
            screen.blit(text, text_rect)
            screen.blit(score_surf, score_rect)


        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
