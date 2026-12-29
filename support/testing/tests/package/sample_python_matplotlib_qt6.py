import os

import matplotlib
from PySide6.QtWidgets import QApplication

# The test has no X11 or Wayland display: Qt draws with its "offscreen"
# platform. When matplotlib finds no display, it refuses to load a Qt
# backend, unless a QApplication already exists. So create it first.
app = QApplication([])
matplotlib.use("QtAgg")

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.qt_compat import QT_API  # noqa: E402

assert QT_API == "PySide6"

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [1, 4, 9])
assert type(fig.canvas).__name__ == "FigureCanvasQTAgg"
fig.canvas.draw()
fig.savefig("/tmp/plot.png")
assert os.path.getsize("/tmp/plot.png") > 0

QApplication.shutdown(app)
