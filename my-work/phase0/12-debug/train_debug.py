"""Lesson 12 practice: a tiny training run to profile, memory-trace, chart and debug.

  python train_debug.py             train, print losses, log to runs/ if tensorboard is installed
  python train_debug.py --memory    show which lines allocate the most memory while loading data
  python train_debug.py --debug     stop in pdb after the first backward pass
  python -m cProfile -s cumtime train_debug.py | head -30
"""
import argparse
import random
import tracemalloc
from pathlib import Path

import torch
import torch.nn as nn


def load_data(n=1200, features=20, seed=0):
    # Built from plain Python lists on purpose, so tracemalloc can see the memory.
    rng = random.Random(seed)
    rows, labels = [], []
    for _ in range(n):
        row = [rng.gauss(0, 1) for _ in range(features)]
        noisy_score = row[0] + row[1] + rng.gauss(0, 1.5)
        rows.append(row)
        labels.append(1 if noisy_score > 0 else 0)
    return torch.tensor(rows), torch.tensor(labels)


def train_epoch(model, x, y, loss_fn, optimizer, debug=False):
    optimizer.zero_grad()
    loss = loss_fn(model(x), y)
    loss.backward()
    if debug:
        breakpoint()
    optimizer.step()
    return loss.item()


@torch.no_grad()
def evaluate(model, x, y, loss_fn):
    return loss_fn(model(x), y).item()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--memory", action="store_true")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--epochs", type=int, default=300)
    args = parser.parse_args()

    if args.memory:
        tracemalloc.start()
    x, y = load_data()
    if args.memory:
        for stat in tracemalloc.take_snapshot().statistics("lineno")[:5]:
            print(stat)
        tracemalloc.stop()

    x_train, y_train = x[:200], y[:200]
    x_val, y_val = x[200:], y[200:]

    torch.manual_seed(0)
    model = nn.Sequential(
        nn.Linear(20, 256), nn.ReLU(),
        nn.Linear(256, 256), nn.ReLU(),
        nn.Linear(256, 2),
    )
    loss_fn = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

    try:
        from torch.utils.tensorboard import SummaryWriter
        writer = SummaryWriter(Path(__file__).parent / "runs" / "overfit")
    except ImportError:
        writer = None
        print("tensorboard not installed: printing losses only")

    for epoch in range(args.epochs):
        train_loss = train_epoch(model, x_train, y_train, loss_fn, optimizer,
                                 debug=args.debug and epoch == 0)
        val_loss = evaluate(model, x_val, y_val, loss_fn)
        if writer:
            writer.add_scalar("loss/train", train_loss, epoch)
            writer.add_scalar("loss/val", val_loss, epoch)
        if epoch % 50 == 0 or epoch == args.epochs - 1:
            print(f"epoch {epoch:3d}  train {train_loss:.4f}  val {val_loss:.4f}")

    if writer:
        writer.close()


if __name__ == "__main__":
    main()
