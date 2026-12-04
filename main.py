"""Entry point for the First-Person Racer game."""

from ursina import Ursina, Entity, color, Text
from game.core.config import (
    WINDOW_TITLE, VSYNC, WINDOW_BORDERLESS, WINDOW_FULLSCREEN,
    TRACK_WIDTH, TRACK_LENGTH
)
from game.entities.car import Car
from game.ui.hud import HUD
from game.systems.lap_system import LapSystem


def create_track():
    """Builds the ground and track barriers."""
    Entity(
        model='plane',
        scale=(TRACK_WIDTH, 1, TRACK_LENGTH),
        texture='white_cube',
        texture_scale=(TRACK_WIDTH, TRACK_LENGTH),
        color=color.dark_gray,
        collider='box'
    )

    Entity(
        model='cube',
        scale=(1, 2, TRACK_LENGTH),
        position=(-TRACK_WIDTH/2, 1, 0),
        color=color.light_gray,
        collider='box'
    )

    Entity(
        model='cube',
        scale=(1, 2, TRACK_LENGTH),
        position=(TRACK_WIDTH/2, 1, 0),
        color=color.light_gray,
        collider='box'
    )


def main():
    """Initializes the engine, game objects, and starts the game loop."""
    app_instance = Ursina(
        title=WINDOW_TITLE,
        vsync=VSYNC,
        borderless=WINDOW_BORDERLESS,
        fullscreen=WINDOW_FULLSCREEN
    )

    create_track()

    car = Car(position=(0, 0.25, -90))
    HUD(car)
    LapSystem(car)

    Text(
        text='Accelerate/Brake | A/D: Steer',
        position=(-0.85, -0.45),
        scale=1,
        color=color.white
    )

    app_instance.run()


if __name__ == '__main__':
    main()