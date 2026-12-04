"""Handles the pre-race countdown."""

from ursina import Entity, Text, camera, color, Sequence, Func, Wait


class Countdown(Entity):
    """Displays a 3-2-1-GO countdown and unlocks input when finished."""

    def __init__(self, car, **kwargs):
        """Starts the countdown sequence on construction."""
        super().__init__(parent=camera.ui, **kwargs)
        self.car = car

        self.label = Text(
            text='3',
            scale=8,
            position=(0, 0),
            color=color.white,
            background=False
        )

        sequence = Sequence(
            Func(self._set_text, '3'),
            Wait(1),
            Func(self._set_text, '2'),
            Wait(1),
            Func(self._set_text, '1'),
            Wait(1),
            Func(self._set_text, 'GO!'),
            Wait(0.5),
            Func(self._finish),
        )
        sequence.start()

    def _set_text(self, text):
        """Updates the countdown label text."""
        self.label.text = text
        if text == 'GO!':
            self.label.color = color.lime

    def _finish(self):
        """Hides the label and unlocks car controls."""
        self.label.enabled = False
        self.car.controls_enabled = True