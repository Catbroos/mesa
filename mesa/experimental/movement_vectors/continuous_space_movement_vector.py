"""A movement vectors subclass used to simulate movement in the continuous space."""

from collections.abc import Callable

from movement_vector import MovementVector

from mesa import Agent
from mesa.time import EventGenerator, Schedule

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

    def move_by_time_interval(
        self, agent: Agent, time_interval: Number
    ) -> EventGenerator:
        """Init the movement using a regular time interval."""
        if not isinstance(agent, Agent):
            raise TypeError(
                "Expected 'agent' to be an instance of Agent class.\n"
                f"Got '{type(agent).__name__}' instead."
            )
        if not isinstance(time_interval, Number):
            raise TypeError(
                "Expected 'time_interval' to be a number.\n"
                f"Got '{type(time_interval).__name__}' instead."
            )

        return agent.model.schedule_recurring(
            self.update_agent_position(agent=agent),
            Schedule(interval=time_interval, start=agent.model.time),
        )
