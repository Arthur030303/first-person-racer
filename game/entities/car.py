"""Defines the player's car entity and its movement logic."""

from ursina import Entity, camera, held_keys, time, clamp, lerp, color
from game.core.config import (
    CAR_MAX_SPEED, CAR_ACCELERATION, CAR_FRICTION,
    CAR_BRAKING_STRENGTH, CAR_STEERING_SPEED, CAR_MAX_STEERING_SPEED,
    CAMERA_HEIGHT_OFFSET, CAMERA_FORWARD_OFFSET
)


class Car(Entity):
    """Represents the player's vehicle, handling physics and camera."""

    def __init__(self, **kwargs):
        """Initializes the car entity and camera."""
        super().__init__(
            model='cube',
            color=color.red,
            scale=(2, 0.5, 4),
            collider='box',
            **kwargs
        )
        self.speed = 0
        self.steering = 0
        self.max_speed = CAR_MAX_SPEED
        self.acceleration = CAR_ACCELERATION
        self.friction = CAR_FRICTION
        self.braking_strength = CAR_BRAKING_STRENGTH
        self.controls_enabled = False

        # First-Person Camera Setup
        self.camera_pivot = Entity(parent=self)
        self.camera_pivot.position = (0, CAMERA_HEIGHT_OFFSET, CAMERA_FORWARD_OFFSET)
        camera.parent = self.camera_pivot
        camera.position = (0, 0, 0)
        camera.rotation = (0, 0, 0)
        camera.fov = 85  # Slightly wider FOV for a sense of speed

    def update(self):
        """Updates car physics and movement every frame."""
        if not self.controls_enabled:
            return

        if held_keys['w']:
            self.speed += self.acceleration * time.dt
        if held_keys['s']:
            self.speed -= self.braking_strength * time.dt

        if not held_keys['w'] and not held_keys['s']:
            if self.speed > 0:
                self.speed -= self.friction * time.dt
            elif self.speed < 0:
                self.speed += self.friction * time.dt

        self.speed = clamp(self.speed, -self.max_speed * 0.3, self.max_speed)

        if abs(self.speed) > 0.5:
            if held_keys['a']:
                self.steering += CAR_STEERING_SPEED * time.dt
            elif held_keys['d']:
                self.steering -= CAR_STEERING_SPEED * time.dt
            else:
                self.steering = lerp(self.steering, 0, time.dt * 5)
        else:
            self.steering = lerp(self.steering, 0, time.dt * 5)

        self.steering = clamp(
            self.steering, -CAR_MAX_STEERING_SPEED, CAR_MAX_STEERING_SPEED
        )

        speed_ratio = self.speed / self.max_speed
        self.rotation_y += self.steering * time.dt * 10 * speed_ratio

        self.position += self.forward * self.speed * time.dt