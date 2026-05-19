"""Run an agent against a game and report a score."""

from __future__ import annotations

import argparse
import importlib
from typing import Any


def class_name_from_module(module_name: str, suffix: str) -> str:
    parts = module_name.split("_")
    return "".join(part.capitalize() for part in parts) + suffix


def load_game(game_name: str) -> type[Any]:
    module = importlib.import_module(f"games.{game_name}")
    class_name = class_name_from_module(game_name, "Env")
    if not hasattr(module, class_name):
        raise ValueError(f"games.{game_name} must define {class_name}")
    return getattr(module, class_name)


def load_agent(agent_name: str) -> type[Any]:
    module = importlib.import_module(f"agents.{agent_name}")
    if not hasattr(module, "Agent"):
        raise ValueError(f"agents.{agent_name} must define Agent")
    return getattr(module, "Agent")


def evaluate(args: argparse.Namespace) -> dict[str, float]:
    env_class = load_game(args.game)
    agent_class = load_agent(args.agent)
    env = env_class()
    agent = agent_class(env.action_space, seed=args.seed)
    episode_rewards: list[float] = []
    completed = 0

    for episode in range(args.episodes):
        if hasattr(agent, "reset"):
            agent.reset()

        reset_seed = None if args.seed is None else args.seed + episode
        state, _ = env.reset(seed=reset_seed)
        reward = 0.0
        total_reward = 0.0
        terminated = False
        truncated = False

        while not (terminated or truncated):
            action = agent.act(state, reward)
            state, reward, terminated, truncated, _ = env.step(action)
            total_reward += reward

        if terminated:
            completed += 1
        episode_rewards.append(total_reward)

    average_reward = sum(episode_rewards) / len(episode_rewards)
    return {
        "score": average_reward,
        "episodes": float(args.episodes),
        "completed": float(completed),
        "completion_rate": completed / args.episodes,
        "best_reward": max(episode_rewards),
        "worst_reward": min(episode_rewards),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate an agent against a game environment."
    )
    parser.add_argument("agent", help="agent module name under agents/, e.g. random_agent")
    parser.add_argument("game", help="game module name under games/, e.g. word_world")
    parser.add_argument("--episodes", type=int, default=20)
    parser.add_argument("--seed", type=int, default=0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.episodes <= 0:
        raise ValueError("episodes must be positive")

    results = evaluate(args)
    print(f"agent={args.agent}")
    print(f"game={args.game}")
    print(f"episodes={int(results['episodes'])}")
    print(f"score={results['score']:.3f}")
    print(f"completed={int(results['completed'])}")
    print(f"completion_rate={results['completion_rate']:.3f}")
    print(f"best_reward={results['best_reward']:.3f}")
    print(f"worst_reward={results['worst_reward']:.3f}")


if __name__ == "__main__":
    main()
