# Word World

Word World is a one-dimensional string game for world-model experiments. The
agent observes the full world as a string and chooses one movement action at a
time.

## State

The state is a fixed-width string made from three symbols:

- `-`: empty space
- `+`: target
- `0`: the player

Default initial state:

```text
-----+--------0------+---+----
```

The player may grow, so the player can occupy more than one adjacent cell:

```text
-----+-------00------+---+----
```

## Actions

The environment has two discrete actions:

```python
LEFT = 0
RIGHT = 1
```

Each action attempts to move the player one cell in that direction.

## Transition Rules

On every valid movement, the player shifts one cell left or right. If the
player reaches a target cell, that target disappears and the player length
increases by one.

Example movement without reaching a target:

```text
before: ----0---+
action: LEFT
after:  ---0----+
```

Example movement that reaches a target:

```text
before: --0+--
action: RIGHT
after:  ---00-
```

If the player tries to move beyond the left or right edge, the state does not
change.

```text
before: 0+
action: LEFT
after:  0+
```

## Rewards

The default reward settings are:

- each step: `-1`
- blocked by an edge: additional `-5`
- target reached: additional `+10`
- all targets cleared: additional `+25`

For example, in `--0+--`, taking `RIGHT` reaches the only target and ends the
episode:

```text
state=---00- reward=34.0
```

That reward is `-1 + 10 + 25`.

## Episode End

The episode terminates when all targets have been cleared. If `max_steps` is
set, the episode truncates when that many steps have been used.

## Random Initialization

The default constructor uses the fixed state shown above. A seeded random
layout can be created with:

```python
from games.word_world import WordWorldEnv

env = WordWorldEnv.random(width=30, food_count=3, seed=123)
state, info = env.reset(seed=42)
```

Random initialization can also be requested for a single reset:

```python
env = WordWorldEnv()
state, info = env.reset(
    seed=42,
    options={"random_init": True, "food_count": 3, "player_length": 1},
)
```

Using the same seed and settings produces the same initial state.

## Gym-Style API

```python
from games.word_world import LEFT, RIGHT, WordWorldEnv

env = WordWorldEnv()
state, info = env.reset()
state, reward, terminated, truncated, info = env.step(LEFT)
```

The `step` method returns:

```python
(state, reward, terminated, truncated, info)
```
