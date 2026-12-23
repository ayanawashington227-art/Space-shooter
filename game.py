import arcade
import math
from typing import Self
import random

SCREEN_WIDTH=900
SCREEN_HEIGHT=600
SCREEN_TITLE="SPACE SHOOTER"
PLAYER_SPEED=5
PLAYER_TURN_SPEED=3
PLAYER_SCALE = 0.3
PLAYER_SHOOT_COOLDOWN = 0.2

BULLET_SPEED = 10
BULLET_SCALE = 0.8

ENEMY_SPAWN_RATE=1
ENEMY_SPEED_MIN=1
ENEMY_SPEED_MAX=3
ENEMY_SCALE=0.3

class Enemy:
    def __init__(self):
        side=random.choice(["top","right","bottom","left"])
        if side=="top":
            self.x= random.uniform(0,SCREEN_WIDTH)
            self.y= SCREEN_HEIGHT+20
        elif side=="right":
            self.x= SCREEN_WIDTH+20
            self.y=random.uniform(0,SCREEN_HEIGHT)
        elif side=="bottom":
            self.x=random.uniform(0,SCREEN_WIDTH)
            self.y=-20
        else:
            self.x=-20
            self.y=random.uniform(0,SCREEN_HEIGHT)

        self.speed=random.uniform(ENEMY_SPEED_MIN,ENEMY_SPEED_MAX)
        self.angle=0
        self.radius=150*ENEMY_SCALE
        self.health=1

    def update(self,player_x,player_y):
        dx=player_x-self.x
        dy=player_y-self.y
        self.angle=math.degrees(math.atan2(dy,dx))

        self.x+=math.cos(math.radians(self.angle))*self.speed
        self.y+=math.sin(math.radians(self.angle))*self.speed

    def draw(self):
        arcade.draw_triangle_filled(
            self.x+math.cos(math.radians(self.angle))*self.radius*2,
            self.y+math.sin(math.radians(self.angle))*self.radius*2,
            self.x+math.cos(math.radians(self.angle+140))*self.radius,
            self.y+math.sin(math.radians(self.angle+140))*self.radius,
            self.x+math.cos(math.radians(self.angle-140))*self.radius,
            self.y+math.sin(math.radians(self.angle-140))*self.radius,
            arcade.color.BLUE
        )
    def is_off_screen(self):
        return(self.x < -50 or self.x > SCREEN_WIDTH+50 or self.y < -50 or self.y > SCREEN_HEIGHT+50)
        
class bullet:
    def __init__(self,x,y,angle):
        self.x=x
        self.y=y
        self.angle=angle
        self.speed=BULLET_SPEED
        self.radius=4*BULLET_SCALE

    def update(self):
        self.x+=math.cos(math.radians(self.angle))*self.speed
        self.y+=math.sin(math.radians(self.angle))*self.speed

    def draw(self):
        arcade.draw_circle_filled(
            self.x, self.y, self.radius, arcade.color.YELLOW)

    def is_off_screen(self):
        return(self.x < 0 or self.x > SCREEN_WIDTH or self.y < 0 or self.y > SCREEN_HEIGHT)
class Explosion:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.radius=5
        self.life=20
    def update(self):
        self.radius+=6
        self.life-=1
    def draw (self):
        arcade.draw_circle_outline(
            self.x,
            self.y,
            self.radius,
            arcade.color.YELLOW,
            4
        )
        arcade.draw_circle_outline(
           self.x,
           self.y,
           max(2,self.radius-8),
           arcade.color.ORANGE_RED,
           3
        )
    def is_dead(self):
        return self.life<=0

class Gamewindow(arcade.Window):
    def __init__(self):
        self.game_state = "MENU"
        super().__init__(SCREEN_WIDTH,SCREEN_HEIGHT,SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        self.player_x = SCREEN_WIDTH//2
        self.player_y = SCREEN_HEIGHT//2
        self.player_angle = 0
        self.player_radius = 150*PLAYER_SCALE

        self.bullets=[]
        self.enemies=[]
        self.explosions=[]
        self.shoot_cooldown=0
        self.enemy_spawn_timer=0
        self.health=100
        self.score=0
        self.stars=[]
        for i in range(120):
           self.stars.append([
             random.randint(0, SCREEN_WIDTH),
             random.randint(0, SCREEN_HEIGHT),
             random.choice([1, 1, 1, 1, 2, 2, 3]),  # mostly tiny stars
             random.uniform(0.3, 1.5)               # slowing speeds
    ])

        self.keys_pressed = set()

    def on_draw(self):
        self.clear()
         #for background stars       
        for star in self.stars:
             arcade.draw_circle_filled(
                 star[0],
                 star[1],
                 star[2],
                 arcade.color.WHITE
    )
        #when game ends
        if self.game_state=="GAME_OVER":
            arcade.draw_text(
                "GAME OVER",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2+40,
                arcade.color.RED,
                40,
                anchor_x="center"
            )
            arcade.draw_text(
                f"Final Score: {self.score}",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2,
                arcade.color.WHITE,
                20,
                anchor_x="center"

            )
            arcade.draw_text(
                "Press R to Restart",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2 - 50,
                arcade.color.YELLOW,
                20,
                anchor_x="center"
            )
            return
        
         #start screen 
        if self.game_state == "MENU":
            arcade.draw_text(
                "SPACE SHOOTER",
                SCREEN_WIDTH //2,
                SCREEN_HEIGHT // 2 + 100,
                arcade.color.WHITE,
                40,
                anchor_x="center"
                )
            arcade.draw_text(
                "press ENTER to start",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2,
                arcade.color.RED,
                24,
                anchor_x="center"
            )
            arcade.draw_text(
                "W A S D = Move\n Mouse = Aim \n Left Click / SPACE = Shoot",
                SCREEN_WIDTH // 2,
                SCREEN_HEIGHT // 2 - 100,
                arcade.color.LIGHT_GRAY,
                16,
                anchor_x="center"
            
            )
            return
        arcade.draw_triangle_filled(
            self.player_x + math.cos(math.radians(self.player_angle)) * self.player_radius * 1.5,
            self.player_y + math.sin(math.radians(self.player_angle)) * self.player_radius * 1.5,
            self.player_x + math.cos(math.radians(self.player_angle + 150)) * self.player_radius,
            self.player_y + math.sin(math.radians(self.player_angle + 150)) * self.player_radius,
            self.player_x + math.cos(math.radians(self.player_angle - 150)) * self.player_radius,
            self.player_y + math.sin(math.radians(self.player_angle - 150)) * self.player_radius,
            arcade.color.WHITE
            )

        arcade.draw_text(f"Health: {self.health}", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 14)
        arcade.draw_text(f"Score: {self.score}", 10, SCREEN_HEIGHT - 60, arcade.color.WHITE, 14)

        if self.game_state == "GAME_OVER":
            arcade.draw_text("GAME OVER - Press R to Restart",SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT//2,arcade.color.RED, 24)

        for bullet in self.bullets:
            bullet.draw()

        for enemy in self.enemies:
            enemy.draw()

        for explosion in self.explosions:
            explosion.draw()
        if self.game_state=="PAUSED":
            arcade.draw_lrbt_rectangle_filled(0,SCREEN_WIDTH,0,SCREEN_HEIGHT,
                (0,0,0,100)
        )
            #menu panel for pause
            arcade.draw_lrbt_rectangle_filled(
                SCREEN_WIDTH//2-200,
                SCREEN_WIDTH//2+200,
                SCREEN_HEIGHT//2-100,
                SCREEN_HEIGHT//2+100,
                arcade.color.NAVY_BLUE
            )
            #border for panel
            arcade.draw_lrbt_rectangle_outline(
                SCREEN_WIDTH//2-200,
                SCREEN_WIDTH//2+200,
                SCREEN_HEIGHT//2-100,
                SCREEN_HEIGHT//2+100,
                arcade.color.WHITE,
                3
            )
            #title for panel
            arcade.draw_text(
                "PAUSED",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2+40,
                arcade.color.YELLOW,
                36,
                anchor_x="center"
            )  
            #score on panel
            arcade.draw_text(
                f"Score:{self.score}",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2,
                arcade.color.WHITE,
                18,
                anchor_x="center"
            )  
            #health on panel
            arcade.draw_text(
                f"Health:{self.health}",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2-30,
                arcade.color.WHITE,
                18,
                anchor_x="center"
            )
            #instructions on the panel
            arcade.draw_text(
                "press ESC to resume game",
                SCREEN_WIDTH//2,
                SCREEN_HEIGHT//2-70,
                arcade.color.LIGHT_GRAY,
                16,
                anchor_x="center"
            )

    def on_update(self, delta_time):
        if self.game_state == "MENU":
          return

        if self.game_state == "PAUSED":
          return

        if self.game_state == "GAME_OVER":
          return
        
    # existing update logic here...

        self.shoot_cooldown -= delta_time
        self.enemy_spawn_timer -= delta_time
        #for shooting mechanism
        if arcade.key.SPACE in self.keys_pressed:
            self.shoot()

        if self.enemy_spawn_timer<=0:
            self.enemies.append(Enemy())
            self.enemy_spawn_timer=ENEMY_SPAWN_RATE
        #movement updates keys W_A_S_D
        if arcade.key.W in self.keys_pressed:
            self.player_y += PLAYER_SPEED
        if arcade.key.S in self.keys_pressed:
            self.player_y -= PLAYER_SPEED
        if arcade.key.A in self.keys_pressed:
            self.player_x -= PLAYER_SPEED
        if arcade.key.D in self.keys_pressed:
            self.player_x += PLAYER_SPEED

        #player position on screen
        self.player_x =max(self.player_radius, min(
            SCREEN_WIDTH - self.player_radius, self.player_x))
        self.player_y =max(self.player_radius, min(
            SCREEN_HEIGHT- self.player_radius, self.player_y))

        #bullet shoot mechnism
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)

        #enemy system
        for enemy in self.enemies[:]:
            enemy.update(self.player_x, self.player_y)

            #distance between the enemy and player
            distance=math.sqrt((enemy.x-self.player_x)**2+(enemy.y-self.player_y)**2)
            
            if distance< enemy.radius + self.player_radius:
                self.health-=10
                self.explosions.append(
                    Explosion(enemy.x,enemy.y)
                )
                self.enemies.remove(enemy)
                if self.health <= 0:
                   self.game_state = "GAME_OVER"

            elif enemy.is_off_screen():
               self.enemies.remove(enemy)
               
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                #distance between the enemy and bullet fired by player
                distance=math.sqrt((bullet.x-enemy.x)**2+(bullet.y-enemy.y)**2)
                #if distance of bullet is touching enemy radius then enemy should get deleted
                if distance < bullet.radius+enemy.radius:
                    self.explosions.append(
                        Explosion(enemy.x,enemy.y)
                    )
                    self.enemies.remove(enemy)#deleting enemy
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)#deleting bullet after it touched enemy
                    self.score+=10#score increases after deleting enemy
                    break
        for star in self.stars:
            star[1] -= star[3]

            if star[1] < 0:
               star[1] = SCREEN_HEIGHT
               star[0] = random.randint(0, SCREEN_WIDTH)
        for explosion in self.explosions[:]:
            explosion.update()
            if explosion.is_dead():
                self.explosions.remove(explosion)

    #shooting mechanism
    def shoot(self):
        if self.shoot_cooldown <= 0:
            bullet_x=self.player_x + \
              math.cos(math.radians(self.player_angle))*self.player_radius
            bullet_y=self.player_y + \
              math.sin(math.radians(self.player_angle))*self.player_radius
            self.bullets.append(bullet(bullet_x, bullet_y, self.player_angle))
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN

   #restart and starting conditions
    def on_key_press(self, key, modifiers):
        print (key)
        self.keys_pressed.add(key)
        if self.game_state == "MENU":
            if key in (arcade.key.ENTER,arcade.key.RETURN):
                print("Starting game...")
                self.game_state = "PLAYING"
            return
        if key == arcade.key.ESCAPE:

           if self.game_state == "PLAYING":
              self.game_state = "PAUSED"

           elif self.game_state == "PAUSED":
              self.game_state = "PLAYING"
    

        if key == arcade.key.R and self.game_state == "GAME_OVER":
            self.restart_game()

    def on_key_release(self, key, modifiers):
            if key in self.keys_pressed:
               self.keys_pressed.remove(key)

    #mouse functions
    def on_mouse_motion(self,x,y,dx,dy):
            if self.game_state=="GAME_OVER":
                return
            dx = x - self.player_x
            dy = y - self.player_y
            self.player_angle=math.degrees(math.atan2(dy,dx)
            )

    def on_mouse_press(self,x,y,button,modifiers):
        if button==arcade.MOUSE_BUTTON_LEFT:
           self.shoot()

    #restart button setup
    def restart_game(self):
        self.player_x=SCREEN_WIDTH//2
        self.player_y=SCREEN_HEIGHT//2
        self.player_angle=0
        self.bullets.clear()
        self.enemies.clear()
        self.keys_pressed.clear()
        self.score=0
        self.health=100
        self.enemy_spawn_timer = 0
        self.shoot_cooldown = 0
        self.game_state = "PLAYING"
    

def main():
    window = Gamewindow()
    arcade.run()
    
if __name__ =="__main__":
    main()