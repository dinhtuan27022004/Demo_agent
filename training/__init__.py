"""
Training system package for Agent Lightning integration.

This package contains:
- TrainingConfig: Training configuration
- Dataset generation: generate_math_dataset, MathTask
- Reward grading: calculate_reward
- OTLP setup: setup_otlp_exporter
- Rollout function: agno_agent_rollout
- Trainer setup: setup_trainer
"""

from .config import TrainingConfig
from .dataset import generate_math_dataset, MathTask
from .grader import calculate_reward, extract_answer
from .otlp import setup_otlp_exporter
from .rollout import agno_agent_rollout, setup_trainer, get_initial_prompt, AGENT_LIGHTNING_AVAILABLE

__all__ = [
    "TrainingConfig",
    "generate_math_dataset",
    "MathTask",
    "calculate_reward",
    "extract_answer",
    "setup_otlp_exporter",
    "agno_agent_rollout",
    "setup_trainer",
    "get_initial_prompt",
    "AGENT_LIGHTNING_AVAILABLE",
]
