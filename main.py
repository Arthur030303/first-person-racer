"""Entry point for the First-Person Racer game."""

from ursina import Ursina, Entity, color, window, camera
from game.core.config import (
    WINDOW_TITLE, VSYNC, WINDOW_BORDERLESS, WINDOW_FULLSCREEN,
    TRACK_WIDTH, TRACK_LENGTH, GRASS_WIDTH,
    SKY_BLUE, ASPHALT_COLOR, GRASS_COLOR, LINE_COLOR, BARRIER_COLOR
)
from game.entities.car import Car
from game.ui.hud import HUD
from game.systems.lap_system import LapSystem
from game.systems.countdown import Countdown


def create_environment():
    """Builds the grass, road, lines, and barriers."""
    
    # 1. Grass
    Entity(
        model='cube',
        scale=(GRASS_WIDTH, 0.1, TRACK_LENGTH),
        position=(-(TRACK_WIDTH/2) - (GRASS_WIDTH/2), -0.05, 0),
        color=GRASS_COLOR,
        unlit=True
    )
    Entity(
        model='cube',
        scale=(GRASS_WIDTH, 0.1, TRACK_LENGTH),
        position=((TRACK_WIDTH/2) + (GRASS_WIDTH/2), -0.05, 0),
        color=GRASS_COLOR,
        unlit=True
    )

    # 2. Road
    Entity(
        model='cube',
        scale=(TRACK_WIDTH, 0.1, TRACK_LENGTH),
        color=ASPHALT_COLOR,
        collider='box',
        unlit=True
    )

    # 3. Center Line (Dashed)
    for i in range(-140, 150, 15):
        Entity(
            model='cube',
            scale=(0.3, 0.1, 5),
            position=(0, 0.06, i),
            color=LINE_COLOR,
            unlit=True
        )

    # 4. Barriers (Segmented blocks along the edges)
    for i in range(-140, 150, 10):
        Entity(
            model='cube',
            scale=(1, 1.2, 8),
            position=(-TRACK_WIDTH/2 - 0.5, 0.6, i),
            color=BARRIER_COLOR,
            collider='box',
            unlit=True
        )
        Entity(
            model='cube',
            scale=(1, 1.2, 8),
            position=(TRACK_WIDTH/2 + 0.5, 0.6, i),
            color=BARRIER_COLOR,
            collider='box',
            unlit=True
        )


def main():
    """Initializes the engine, game objects, and starts the game loop."""
    app_instance = Ursina(
        title=WINDOW_TITLE,
        vsync=VSYNC,
        borderless=WINDOW_BORDERLESS,
        fullscreen=WINDOW_FULLSCREEN
    )

    # Set the sky background properly (Both of these ensure it sticks)
    window.color = SKY_BLUE
    camera.background_color = SKY_BLUE

    create_environment()

    # --- Game Objects ---
    car = Car(position=(0, 0.25, -130))
    lap_system = LapSystem(car)
    HUD(car, lap_system)
    Countdown(car)
    
    # --- Fix Checkpoint Visuals ---
    lap_system.checkpoint.scale = (TRACK_WIDTH, 3, 0.5)
    lap_system.checkpoint.position = (0, 1.5, 130)
    # Use rgba32 for transparency (120 is the alpha/transparency value)
    lap_system.checkpoint.color = color.rgba32(0, 255, 255, 120)
    lap_system.checkpoint.unlit = True

    app_instance.run()


if __name__ == '__main__':
    main()