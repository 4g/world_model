"""Gym-style environment for the one-dimensional word world.

The world is a fixed-width string containing empty cells ("-"), food ("+"),
and the player body ("0"). The player starts as one cell and grows by one
cell whenever a move causes it to touch food.
"""

from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Any


LEFT = 0
RIGHT = 1


@dataclass(frozen=True)
class StepResult:
    """Structured form of a Gymnasium-style step result."""

    observation: str
    reward: float
    terminated: bool
    truncated: bool
    info: dict[str, Any]


@dataclass(frozen=True)
class DiscreteSpace:
    """Minimal equivalent of `gymnasium.spaces.Discrete` for this project."""

    n: int

    def sample(self) -> int:
        return random.randrange(self.n)

    def contains(self, value: Any) -> bool:
        return isinstance(value, int) and 0 <= value < self.n


@dataclass(frozen=True)
class WordSpace:
    """Simple string observation space for fixed-width word worlds."""

    width: int
    alphabet: str = "-+0"

    def contains(self, value: Any) -> bool:
        return (
            isinstance(value, str)
            and len(value) == self.width
            and all(cell in self.alphabet for cell in value)
        )


class WordWorldEnv:
    """A small one-dimensional food collection environment.

    Actions:
        0: move left
        1: move right

    `step` follows the Gymnasium API and returns:
        observation, reward, terminated, truncated, info
    """

    metadata = {"render_modes": ["ansi"]}
    action_meanings = {LEFT: "left", RIGHT: "right"}

    def __init__(
        self,
        world: str = "-----+--------0------+---+----",
        *,
        random_init: bool = False,
        seed: int | None = None,
        food_count: int | None = None,
        player_length: int | None = None,
        max_steps: int | None = None,
        move_reward: float = -1.0,
        food_reward: float = 10.0,
        wall_reward: float = -5.0,
        completion_reward: float = 25.0,
    ) -> None:
        if not random_init and world.count("0") == 0:
            raise ValueError("world must contain at least one player cell: '0'")
        if any(cell not in "-+0" for cell in world):
            raise ValueError("world may only contain '-', '+', and '0'")

        self.initial_world = world
        self.random_init = random_init
        self.initial_food_count = world.count("+") if food_count is None else food_count
        self.initial_player_length = (
            world.count("0") if player_length is None else player_length
        )
        self.max_steps = max_steps
        self.move_reward = move_reward
        self.food_reward = food_reward
        self.wall_reward = wall_reward
        self.completion_reward = completion_reward

        self.width = len(world)
        self._rng = random.Random(seed)
        self.action_space = DiscreteSpace(2)
        self.observation_space = WordSpace(self.width)
        self.food: set[int] = set()
        self.player_left = 0
        self.player_length = 1
        self.steps = 0
        self._terminated = False
        self._truncated = False

        self._validate_random_config(
            food_count=self.initial_food_count,
            player_length=self.initial_player_length,
        )
        self.reset()

    def reset(
        self, *, seed: int | None = None, options: dict[str, Any] | None = None
    ) -> tuple[str, dict[str, Any]]:
        """Reset the world and return `(observation, info)`.

        Passing `seed` makes random initialization reproducible. By default the
        environment resets to `initial_world`; set `random_init=True` on the
        environment or pass `options={"random_init": True}` to sample a fresh
        layout with the same width.
        """

        if seed is not None:
            self._rng.seed(seed)

        options = options or {}
        random_init = bool(options.get("random_init", self.random_init))
        food_count = int(options.get("food_count", self.initial_food_count))
        player_length = int(options.get("player_length", self.initial_player_length))

        if random_init:
            self._reset_random(food_count=food_count, player_length=player_length)
        else:
            self._reset_from_initial_world()

        self.steps = 0
        self._terminated = False
        self._truncated = False

        return self._observation(), self._info(random_init=random_init)

    @classmethod
    def random(
        cls,
        *,
        seed: int | None = None,
        width: int = 30,
        food_count: int = 3,
        player_length: int = 1,
        **kwargs: Any,
    ) -> "WordWorldEnv":
        """Create an environment that samples a seeded random layout on reset."""

        if width <= 0:
            raise ValueError("width must be positive")
        world = "-" * width
        return cls(
            world,
            random_init=True,
            seed=seed,
            food_count=food_count,
            player_length=player_length,
            **kwargs,
        )

    def _reset_from_initial_world(self) -> None:
        player_cells = [i for i, cell in enumerate(self.initial_world) if cell == "0"]
        expected_cells = list(range(player_cells[0], player_cells[-1] + 1))
        if player_cells != expected_cells:
            raise ValueError("initial player cells must be contiguous")

        self.food = {i for i, cell in enumerate(self.initial_world) if cell == "+"}
        self.player_left = player_cells[0]
        self.player_length = len(player_cells)

    def _reset_random(self, *, food_count: int, player_length: int) -> None:
        self._validate_random_config(
            food_count=food_count,
            player_length=player_length,
        )
        self.player_length = player_length
        self.player_left = self._rng.randrange(self.width - player_length + 1)

        player_cells = set(range(self.player_left, self.player_left + self.player_length))
        available_food_cells = [
            index for index in range(self.width) if index not in player_cells
        ]
        self.food = set(self._rng.sample(available_food_cells, food_count))

    def _validate_random_config(self, *, food_count: int, player_length: int) -> None:
        if food_count < 0:
            raise ValueError("food_count must be non-negative")
        if player_length <= 0:
            raise ValueError("player_length must be positive")
        if player_length > self.width:
            raise ValueError("player_length cannot exceed world width")
        if food_count > self.width - player_length:
            raise ValueError("food_count must fit outside the initial player cells")

    def step(self, action: int) -> tuple[str, float, bool, bool, dict[str, Any]]:
        """Move the player one cell left or right.

        Returns `(observation, reward, terminated, truncated, info)`.
        """

        if self._terminated or self._truncated:
            raise RuntimeError("step called after episode ended; call reset() first")
        if not self.action_space.contains(action):
            raise ValueError(f"invalid action {action!r}; expected 0=left or 1=right")

        direction = -1 if action == LEFT else 1
        new_left = self.player_left + direction
        new_right = new_left + self.player_length - 1
        reward = self.move_reward
        ate_food = False
        hit_wall = new_left < 0 or new_right >= self.width

        if hit_wall:
            reward += self.wall_reward
        else:
            covered_cells = set(range(new_left, new_right + 1))
            touched_food = covered_cells & self.food
            if touched_food:
                ate_food = True
                self.food -= touched_food
                self.player_length += 1
                reward += self.food_reward * len(touched_food)

            self.player_left = new_left

        self.steps += 1
        self._terminated = not self.food
        self._truncated = self.max_steps is not None and self.steps >= self.max_steps

        if self._terminated:
            reward += self.completion_reward

        return (
            self._observation(),
            reward,
            self._terminated,
            self._truncated,
            self._info(ate_food=ate_food, hit_wall=hit_wall),
        )

    def render(self) -> str:
        """Return the current world string."""

        return self._observation()

    @property
    def unwrapped(self) -> "WordWorldEnv":
        """Gym-compatible access to the base environment."""

        return self

    def _observation(self) -> str:
        cells = ["-"] * self.width
        for index in self.food:
            cells[index] = "+"
        for index in range(self.player_left, self.player_left + self.player_length):
            if 0 <= index < self.width:
                cells[index] = "0"
        return "".join(cells)

    def _info(
        self,
        *,
        ate_food: bool = False,
        hit_wall: bool = False,
        random_init: bool | None = None,
    ) -> dict[str, Any]:
        return {
            "steps": self.steps,
            "player_left": self.player_left,
            "player_length": self.player_length,
            "food_remaining": len(self.food),
            "ate_food": ate_food,
            "hit_wall": hit_wall,
            "random_init": random_init if random_init is not None else self.random_init,
        }


if __name__ == "__main__":
    env = WordWorldEnv(random_init=True, seed=100)
    observation, _ = env.reset()
    print(f"state={observation} reward=0.0")
    for _ in range(100):
        action = random.choice([LEFT, RIGHT])
        observation, reward, terminated, truncated, _ = env.step(action)
        print(f"state={observation} reward={reward}")
        if terminated or truncated:
            break
