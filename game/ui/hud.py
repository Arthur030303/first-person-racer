"""Heads-up display for the racing game."""

from ursina import Entity, Text, camera, color
from game.systems.lap_system import format_time


class HUD(Entity):
    """Displays speed, lap number, current lap, and best lap."""

    def __init__(self, car, lap_system, **kwargs):
        """Initializes all HUD text elements."""
        super().__init__(parent=camera.ui, **kwargs)
        self.car = car
        self.lap_system = lap_system

        # Bottom-Right: Speed (Like MotoGP)
        self.speed_text = Text(
            text='0 km/h',
            position=(0.45, -0.4),
            scale=1.5,
            color=color.white,
            background=True,
            background_color=color.rgba(0, 0, 0, 150)
        )
        
        # Top-Right: Timer
        self.current_lap_text = Text(
            text='00:00.00',
            position=(0.35, 0.45),
            scale=1.5,
            color=color.white,
            background=True,
            background_color=color.rgba(0, 0, 0, 150)
        )
        
        # Top-Right (Below Timer): Best Lap
        self.best_lap_text = Text(
            text='Best: --:--.--',
            position=(0.3, 0.35),
            scale=1.0,
            color=color.lime,
            background=True,
            background_color=color.rgba(0, 0, 0, 150)
        )

        # Top-Left: Lap counter
        self.lap_text = Text(
            text='Lap 1',
            position=(-0.45, 0.45),
            scale=1.5,
            color=color.white,
            background=True,
            background_color=color.rgba(0, 0, 0, 150)
        )

    def update(self):
        """Updates all HUD text every frame."""
        self.speed_text.text = f'{int(self.car.speed * 10)} km/h'
        self.lap_text.text = f'LAP {self.lap_system.lap_count + 1}'

        current = self.lap_system.get_current_lap_time()
        self.current_lap_text.text = format_time(current)

        if self.lap_system.best_lap_time is not None:
            self.best_lap_text.text = (
                f'BEST: {format_time(self.lap_system.best_lap_time)}'
            )