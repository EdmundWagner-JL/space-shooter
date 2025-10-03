import pgzrun

WIDTH=800
HEIGHT=600

level = 1
game = True
score = 0
lives = 3
ship = Actor("space_ship")
ship.pos = 400, 500
bullets =[]
wasps = []
def draw(): 
    global game
    screen.blit("stars", (0, 0))
    ship.draw()
    for bullet in bullets:
        bullet.draw()
    for wasp in wasps:
        wasp.draw()
    screen.draw.text(str(lives), (750, 10), color="orange", fontsize=50)

    screen.draw.text("Score:" + str(score), (10, 10), color="orange", fontsize=50)

    if game == False:
        screen.fill("white")
        screen.draw.text("GAME OVER", center = (400, 300), color="red", fontsize=80)
    
    screen.draw.text("LEVEL" + str(level), center=(400, 30), color="green", fontsize=50)
               
    


def spawn_Wasps():
    global level
    if level <= 5:
        for l in range(level):
            for i in range(0, 12):
                wasp = Actor("wasp")
                wasp.x = 100 + 50 * i
                wasp.y = 50 + 50 * l
                wasps.append(wasp)

def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet")
        bullet.pos = ship.x, ship.y - 50
        bullets.append(bullet)
        sounds.eep.play()

def update(): 
    global wasps, bullets, lives, score, level, game
    
    if lives <= 0:
        game = False

    if keyboard.a:
        if ship.x > 50:
            ship.x -= 5
    if keyboard.d:
        if ship.x < 750:
            ship.x += 5
    for bullet in bullets[:]:
        bullet.y -= 10
        if bullet.y < 0:
            bullets.remove(bullet)
    for wasp in wasps[:]:
        wasp.y += 1
        if wasp.y >550:
            wasps.remove(wasp)
            lives -= 1
        for bullet in  bullets[:]:
                if wasp.colliderect(bullet):
                    bullets.remove(bullet)
                    wasps.remove(wasp)
                    global score
                    score += 10
                    sounds.explosion.play()
        
        if ship.colliderect(wasp):
            wasps.remove(wasp)
            lives -= 1
        
        if len(wasps) == 0:
            level += 1
            spawn_Wasps()
                 
spawn_Wasps()
pgzrun.go()
