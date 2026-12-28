"""A movement vectors subclass used to simulate movement in the continuous space."""

from collections.abc import Callable

from movement_vector import MovementVector

Number = int | float


class ContinuousSpaceMovementVector(MovementVector):
    """Represent a movement vector defined by position functions. It's used to simulate movement in the continuous space."""

    def __init__(
        self,
        x_position_function: Callable[[Number], Number],
        y_position_function: Callable[[Number], Number],
        inv_x_position_function: Callable[[Number], Number] | None = None,
        inv_y_position_function: Callable[[Number], Number] | None = None,
    ) -> None:
        """Create a movement vector for continuous space that supports position functions and reverse position functions."""
        super().__init__(
            x_position_function=x_position_function,
            y_position_function=y_position_function,
            inv_x_position_function=inv_x_position_function,
            inv_y_position_function=inv_y_position_function,
        )
