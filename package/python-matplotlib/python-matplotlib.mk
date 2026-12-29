################################################################################
#
# python-matplotlib
#
################################################################################

PYTHON_MATPLOTLIB_VERSION = 3.11.2
PYTHON_MATPLOTLIB_SOURCE = matplotlib-$(PYTHON_MATPLOTLIB_VERSION).tar.gz
PYTHON_MATPLOTLIB_SITE = https://files.pythonhosted.org/packages/e7/c8/9aa712a0afb882649424dd8de8ad9aa6235e796e84c6052e8f6dc1598d0d
PYTHON_MATPLOTLIB_LICENSE = Python-2.0
PYTHON_MATPLOTLIB_LICENSE_FILES = LICENSE/LICENSE
PYTHON_MATPLOTLIB_DEPENDENCIES = \
	freetype \
	host-pkgconf \
	host-python-certifi \
	host-python-numpy \
	host-python-setuptools-scm \
	libpng \
	libraqm \
	python-cycler \
	python-pybind \
	qhull
PYTHON_MATPLOTLIB_CONF_OPTS = \
	-Dmacosx=false \
	-Dsystem-freetype=true \
	-Dsystem-libraqm=true \
	-Dsystem-qhull=true
PYTHON_MATPLOTLIB_CONF_ENV += \
	_PYTHON_SYSCONFIGDATA_NAME=$(PKG_PYTHON_SYSCONFIGDATA_NAME) \
	PYTHONPATH=$(PYTHON3_PATH)

# The Qt backend of matplotlib finds the Python bindings of Qt at run
# time: PyQt5 with Qt5, PySide6 with Qt6.
ifeq ($(BR2_PACKAGE_PYTHON_MATPLOTLIB_QT),y)
ifeq ($(BR2_PACKAGE_QT5),y)
PYTHON_MATPLOTLIB_DEPENDENCIES += python-pyqt5
else
PYTHON_MATPLOTLIB_DEPENDENCIES += python-pyside6
endif
endif

$(eval $(meson-package))
