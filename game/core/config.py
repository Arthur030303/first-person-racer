"""Configuration settings for the First-Person Racer game."""

from ursina import color

# Window Configuration
WINDOW_TITLE = "First-Person Racer"
WINDOW_BORDERLESS = False
WINDOW_FULLSCREEN = False
VSYNC = True

# Car Physics
CAR_MAX_SPEED = 30.0
CAR_ACCELERATION = 0.35
CAR_BRAKING_STRENGTH = 30.0
CAR_FRICTION = 1.5
CAR_STEERING_SPEED = 80.0
CAR_MAX_STEERING_SPEED = 1.6

# Camera Settings
CAMERA_HEIGHT_OFFSET = 1.2
CAMERA_FORWARD_OFFSET = 0.0

# Track Dimensions
TRACK_WIDTH = 16
TRACK_LENGTH = 300
GRASS_WIDTH = 100

# Colors (Using rgb32 to support standard 0-255 values)
SKY_BLUE = color.rgb32(100, 160, 220)
ASPHALT_COLOR = color.rgb32(50, 50, 55)      # Dark gray road
GRASS_COLOR = color.rgb32(60, 160, 60)       # Real grass green
BARRIER_COLOR = color.rgb32(220, 60, 60)     # Red barriers
LINE_COLOR = color.white