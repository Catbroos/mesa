"""Movement vector utilities for position and inverse position functions."""

from collections.abc import Callable

Number = int | float


class MovementVector:
    """Represent a movement vector defined by position functions."""

    def __init__(
        self,
        x_position_function: Callable[[Number], Number],
        y_position_function: Callable[[Number], Number],
        inv_x_position_function: Callable[[Number], Number] | None = None,
        inv_y_position_function: Callable[[Number], Number] | None = None,
    ) -> None:
        """Create a movement vector with position and reverse position functions.

        It has type guard clauses to verify whether the parameters are callables, but does not verify whether the callables' arguments and their return values are numbers.
        In the future, add type guard clauses to verify whether the callables receive a number and return a number. Also, in the future, replace 'x_position_function' and 'y_position_function' parameters with a 'position_functions' parameter containing all position functions, allowing users to work with any number of dimensions. This will also be done for 'inv_x_position_function' and 'inv_y_position_function' parameters as well.
        """
        if not callable(x_position_function):
            raise TypeError(
                "The parameter 'x_position_function' type should be a callable\n"
                "that receives a number and returns a number.\n"
                f"Got '{type(x_position_function).__name__}' instead."
            )
        if not callable(y_position_function):
            raise TypeError(
                "The parameter 'y_position_function' type should be a callable\n"
                "that receives a number and returns a number.\n"
                f"Got '{type(y_position_function).__name__}' instead."
            )
        if (
            not callable(inv_x_position_function)
            and inv_x_position_function is not None
        ):
            raise TypeError(
                "The parameter 'inv_x_position_function' type should be a callable\n"
                "that receives a number and returns a number, or should be None.\n"
                f"Got '{type(inv_x_position_function).__name__}' instead."
            )
        if (
            not callable(inv_y_position_function)
            and inv_y_position_function is not None
        ):
            raise TypeError(
                "The parameter 'inv_y_position_function' type should be a callable\n"
                "that receives a number and returns a number, or should be None.\n"
                f"Got '{type(inv_y_position_function).__name__}' instead."
            )

        self.x_position_function = x_position_function
        self.y_position_function = y_position_function
        self.inv_x_position_function = inv_x_position_function
        self.inv_y_position_function = inv_y_position_function

    def update_x_position_function(
        self,
        new_x_position_function: Callable[[Number], Number],
    ) -> None:
        """Update the vector's 'x_position_function' to a new position function."""
        if not callable(new_x_position_function):
            raise TypeError(
                "The parameter 'new_x_position_function' type should be a callable that to receive a number and return a number.\n"
                f"But it is '{type(new_x_position_function).__name__}'."
            )

        self.x_position_function = new_x_position_function

    def update_y_position_function(
        self,
        new_y_position_function: Callable[[Number], Number],
    ) -> None:
        """Update the vector's 'y_position_function' to a new position function."""
        if not callable(new_y_position_function):
            raise TypeError(
                "The parameter 'new_y_position_function' type should be a callable that to receive a number and return a number.\n"
                f"But it is '{type(new_y_position_function).__name__}'."
            )

        self.y_position_function = new_y_position_function

    def update_inv_x_position_function(
        self,
        new_inv_x_position_function: Callable[[Number], Number],
    ) -> None:
        """Update the vector's 'inv_x_position_function' to a new reverse position function."""
        if not callable(new_inv_x_position_function):
            raise TypeError(
                "The parameter 'new_inv_x_position_function' type should be a callable that to receive a number and return a number.\n"
                f"But it is '{type(new_inv_x_position_function).__name__}'."
            )

        self.inv_x_position_function = new_inv_x_position_function

    def update_inv_y_position_function(
        self,
        new_inv_y_position_function: Callable[[Number], Number],
    ) -> None:
        """Update the vector's 'inv_x_position_function' to a new reverse position function."""
        if not callable(new_inv_y_position_function):
            raise TypeError(
                "The parameter 'new_inv_y_position_function' type should be a callable that to receive a number and return a number.\n"
                f"But it is '{type(new_inv_y_position_function).__name__}'."
            )

        self.inv_y_position_function = new_inv_y_position_function
