"""Lap tracking, timing, and checkpoint logic."""

from ursina import Entity, color, time
from game.core.config import TRACK_WIDTH


class LapSystem(Entity):
    """Tracks laps, times each lap, and remembers the best lap."""

    def __init__(self, car, **kwargs):
        """Initializes checkpoints and lap state."""
        super().__init__(**kwargs)
        self.car = car

        self.lap_count = 0
        self.lap_times = []
        self.best_lap_time = None
        self.current_lap_start = time.time()

        self.checkpoint_passed = False
        # Make the checkpoint a transparent gate
        self.checkpoint = Entity(
            model='cube',
            scale=(TRACK_WIDTH, 4, 1),
            position=(0, 2, 100),  # Placed at the end of the track
            color=color.azure,
            visible=True,
            collider='box',
            unlit=True,
            alpha=0.4
        )

    def update(self):
        """Checks for lap completion."""
        if self.car.intersects(self.checkpoint).hit:
            if not self.checkpoint_passed:
                self._complete_lap()
        else:
            if self.checkpoint_passed:
                self.checkpoint_passed = False
                self.checkpoint.color = color.azure

    def _complete_lap(self):
        """Called when the player crosses the checkpoint."""
        self.checkpoint_passed = True
        self.lap_count += 1

        now = time.time()
        lap_duration = now - self.current_lap_start
        self.lap_times.append(lap_duration)

        if self.best_lap_time is None or lap_duration < self.best_lap_time:
            self.best_lap_time = lap_duration
            self.checkpoint.color = color.lime  # Turn green on new best lap
        else:
            self.checkpoint.color = color.yellow

        self.current_lap_start = now
        print(f"Lap {self.lap_count}: {lap_duration:.2f}s "
              f"| Best: {self.best_lap_time:.2f}s")

    def get_current_lap_time(self):
        """Returns seconds since the current lap started."""
        return time.time() - self.current_lap_start


def format_time(seconds):
    """Formats a float in seconds as MM:SS.mm."""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    millis = int((seconds * 100) % 100)
    return f"{minutes:02d}:{secs:02d}.{millis:02d}"