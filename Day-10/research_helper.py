"""Day 10 helper: record an experiment configuration for reproducibility."""
import json
import platform
import random
import sys
from datetime import datetime

REQUIRED_KEYS = ["dataset", "split", "seed", "metrics", "hyperparameters"]


def build_record(config):
    """Add environment details to the user's configuration."""
    record = dict(config)
    record["environment"] = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "recorded_at": datetime.now().isoformat(timespec="seconds"),
    }
    return record


def validate(config):
    """List required reproducibility fields that are missing."""
    return [key for key in REQUIRED_KEYS if key not in config]


def methods_paragraph(config):
    """Generate a draft methods sentence from the configuration."""
    hp = ", ".join(f"{k} = {v}" for k, v in config["hyperparameters"].items())
    return (f"We trained on {config['dataset']} using a {config['split']} split and a fixed random "
            f"seed of {config['seed']}. Hyperparameters were {hp}. We report {', '.join(config['metrics'])}.")


if __name__ == "__main__":
    config = {
        "dataset": "CIFAR-10",
        "split": "80/10/10",
        "seed": 42,
        "metrics": ["accuracy", "F1"],
        "hyperparameters": {"learning_rate": 0.001, "batch_size": 64, "epochs": 30},
    }
    random.seed(config["seed"])  # seeding the generator keeps random choices repeatable
    missing = validate(config)
    print("Missing fields:", missing if missing else "none")
    print(json.dumps(build_record(config), indent=2))
    print("\nDraft sentence:\n" + methods_paragraph(config))
