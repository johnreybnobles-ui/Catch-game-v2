from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.graphics import Rectangle, Ellipse, Color
from kivy.clock import Clock
from kivy.core.window import Window
import random

class Game(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0
        self.lives = 3
        self.speed = 5
        self.paddle_x = Window.width / 2 - 60
        self.ball_x = random.randint(0, int(Window.width - 40))
        self.ball_y = Window.height
        self.label = Label(text="Score: 0  Lives: 3", font_size=24,
                           pos=(10, Window.height - 50), size=(300, 40))
        self.add_widget(self.label)
        Clock.schedule_interval(self.update, 1/60)

    def on_touch_move(self, touch):
        self.paddle_x = touch.x - 60

    def on_touch_down(self, touch):
        self.paddle_x = touch.x - 60
        if self.lives <= 0:
            self.score = 0
            self.lives = 3
            self.speed = 5
            self.reset_ball()

    def reset_ball(self):
        self.ball_x = random.randint(0, int(Window.width - 40))
        self.ball_y = Window.height

    def update(self, dt):
        if self.lives <= 0:
            self.label.text = f"GAME OVER! Score: {self.score}\nTap to restart"
            return
        self.ball_y -= self.speed
        if self.ball_y < 70 and self.paddle_x < self.ball_x + 40 and self.ball_x < self.paddle_x + 120:
            self.score += 1
            self.speed += 0.3
            self.reset_ball()
        elif self.ball_y < 0:
            self.lives -= 1
            self.reset_ball()
        self.label.text = f"Score: {self.score}  Lives: {self.lives}"
        self.canvas.clear()
        with self.canvas:
            Color(0, 0.8, 1)
            Rectangle(pos=(self.paddle_x, 30), size=(120, 20))
            Color(1, 0.3, 0.3)
            Ellipse(pos=(self.ball_x, self.ball_y), size=(40, 40))

class CatchApp(App):
    def build(self):
        return Game()

CatchApp().run()
