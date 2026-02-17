import turtle
import random

# Setup the screen
screen = turtle.Screen()
screen.title("Space Shooter Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)

# Game variables
score = 0
game_running = True

# Create player
player = turtle.Turtle()
player.shape("triangle")
player.color("green")
player.penup()
player.goto(0, -250)
player.setheading(90)

# Create bullet
bullet = turtle.Turtle()
bullet.shape("square")
bullet.color("yellow")
bullet.penup()
bullet.goto(0, -200)
bullet.hideturtle()
bullet_speed = 10

# Create enemies list
enemies = []
enemy_speed = 2

# Create score display
score_pen = turtle.Turtle()
score_pen.color("white")
score_pen.penup()
score_pen.goto(-350, 250)
score_pen.hideturtle()
score_pen.write("Score: 0", align="left", font=("Arial", 16, "normal"))

# Create game over display
game_over_pen = turtle.Turtle()
game_over_pen.color("red")
game_over_pen.penup()
game_over_pen.goto(0, 0)
game_over_pen.hideturtle()

# Functions
def create_enemy():
    """Create a new enemy at random x position"""
    enemy = turtle.Turtle()
    enemy.shape("square")
    enemy.color("red")
    enemy.penup()
    enemy.goto(random.randint(-350, 350), 280)
    enemies.append(enemy)

def move_left():
    """Move player left"""
    x = player.xcor()
    if x > -350:
        player.setx(x - 20)

def move_right():
    """Move player right"""
    x = player.xcor()
    if x < 350:
        player.setx(x + 20)

def fire_bullet():
    """Fire the bullet"""
    if not bullet.isvisible():
        bullet.goto(player.xcor(), player.ycor() + 20)
        bullet.showturtle()

def update_bullet():
    """Update bullet position"""
    if bullet.isvisible():
        y = bullet.ycor()
        y += bullet_speed
        bullet.sety(y)
        
        # Hide bullet if it goes off screen
        if y > 300:
            bullet.hideturtle()

def update_enemies():
    """Update all enemies"""
    for enemy in enemies:
        y = enemy.ycor()
        y -= enemy_speed
        enemy.sety(y)
        
        # Check if enemy hit the bottom (game over)
        if y < -300:
            game_over()

def check_collisions():
    """Check for bullet-enemy collisions"""
    global score
    
    if bullet.isvisible():
        for enemy in enemies:
            # Check if bullet hits enemy
            if bullet.distance(enemy) < 20:
                # Remove enemy
                enemy.goto(1000, 1000)  # Move off screen
                enemies.remove(enemy)
                
                # Hide bullet
                bullet.hideturtle()
                
                # Update score
                score += 10
                score_pen.clear()
                score_pen.write(f"Score: {score}", align="left", font=("Arial", 16, "normal"))
                
                # Create new enemy
                create_enemy()
                break

def game_over():
    """End the game"""
    global game_running
    game_running = False
    game_over_pen.write("GAME OVER!", align="center", font=("Arial", 40, "bold"))
    game_over_pen.goto(0, -50)
    game_over_pen.write(f"Final Score: {score}", align="center", font=("Arial", 20, "normal"))

def restart_game():
    """Restart the game"""
    global score, game_running
    
    # Reset variables
    score = 0
    game_running = True
    
    # Clear enemies
    for enemy in enemies:
        enemy.goto(1000, 1000)
    enemies.clear()
    
    # Reset player and bullet
    player.goto(0, -250)
    bullet.hideturtle()
    
    # Reset score display
    score_pen.clear()
    score_pen.write("Score: 0", align="left", font=("Arial", 16, "normal"))
    
    # Hide game over text
    game_over_pen.clear()
    game_over_pen.hideturtle()
    
    # Create initial enemies
    for _ in range(5):
        create_enemy()

# Keyboard bindings
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(fire_bullet, "space")
screen.onkeypress(restart_game, "r")

# Create initial enemies
for _ in range(5):
    create_enemy()

# Main game loop
enemy_spawn_timer = 0

while True:
    screen.update()
    
    if game_running:
        # Update game elements
        update_bullet()
        update_enemies()
        check_collisions()
        
        # Spawn new enemies periodically
        enemy_spawn_timer += 1
        if enemy_spawn_timer > 60:  # Every 60 frames
            create_enemy()
            enemy_spawn_timer = 0
    else:
        # Show restart message
        if not game_over_pen.isvisible():
            game_over_pen.showturtle()

# Keep window open (this won't be reached)
turtle.done()

