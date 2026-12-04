"""Defines the logic for tracking laps and checkpoints."""

from ursina import Entity, color

class LapSystem(Entity):
    """Tracks when the player passes a checkpoint to count laps."""

    def __init__(self, car, **kwargs):
        """Initializes the checkpoint trigger and lap counters."""
        super().__init__(**kwargs)
        self.car = car
        self.lap_count = 0
        self.checkpoint_passed = False
        
        self.checkpoint = Entity(
            model='cube',
            scale=(20, 5, 2),
            position=(0, 2.5, 95),
            color=color.azure,
            visible=True,
            collider='box'
        )
        self.checkpoint.alpha = 0.5

    def update(self):
        """Checks for intersection between the car and the checkpoint."""
        if self.car.intersects(self.checkpoint).hit:
            if not self.checkpoint_passed:
                self.checkpoint_passed = True
                self.lap_count += 1
                print(f'Lap {self.lap_count} completed!')
                self.checkpoint.color = color.lime
        else:
            if self.checkpoint_passed:
                self.checkpoint_passed = False
                self.checkpoint.color = color.azure
