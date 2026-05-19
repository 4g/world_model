"""Random action agent."""

from __future__ import annotations

import random
from typing import Any


class Agent:
    """Agent that samples uniformly from the game's action space."""

    def __init__(self, action_space: Any, *, seed: int | None = None) -> None:
        self.action_space = action_space
        self._rng = random.Random(seed)

    def reset(self) -> None:
        """Reset per-episode agent state."""

    def act(self, state: Any, reward: float = 0.0) -> int:
        """Return the next action."""

        del state, reward
        if hasattr(self.action_space, "n"):
            return self._rng.randrange(self.action_space.n)
        return self.action_space.sample()
