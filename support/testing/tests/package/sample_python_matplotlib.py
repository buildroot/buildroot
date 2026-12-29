import os

import matplotlib
import matplotlib.pyplot as plt


def plot(name):
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 4, 9])
    fig.savefig(name)
    assert os.path.getsize(name) > 0


# Agg draws to memory: it needs no display.
matplotlib.use("Agg")
plot("/tmp/plot.png")
plot("/tmp/plot.svg")
