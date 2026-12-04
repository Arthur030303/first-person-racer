"""Defines the Heads-Up Display (HUD) for the game."""

from ursina import Entity, Text, camera, color, time

class HUD(Entity):
    """Displays speed and elapsed time to the player."""

    def __init__(self, car, **kwargs):
        """Initializes the HUD elements."""
        super().__init__(parent=camera.ui, **kwargs)
        self.car = car
        
        self.speed_text = Text(
            text='0 km/h',
            position=(-0.85, 0.45),
            scale=2,
            color=color.white,
            background=True
        )
        
        self.time_text = Text(
            text='00:00.00',
            position=(0.6, 0.45),
            scale=2,
            color=color.white,
            background=True
        )
        self.elapsed_time = 0

    def update(self):
        """Updates the HUD text every frame."""
        display_speed = int(self.car.speed * 10)
        self.speed_text.text = f'{display_speed} km/h'

        self.elapsed_time += time.dt
        minutes = int(self.elapsed_time // 60)
        seconds = int(self.elapsed_time % 60)
        milliseconds = int((self.elapsed_time * 100) % 100)
        self.time_text.text = f'{minutes:02d}:{seconds:02d}.{milliseconds:02d}'
