################################################################################
#
# python-mdit-py-plugins
#
################################################################################

PYTHON_MDIT_PY_PLUGINS_VERSION = 0.7.0
PYTHON_MDIT_PY_PLUGINS_SOURCE = mdit_py_plugins-$(PYTHON_MDIT_PY_PLUGINS_VERSION).tar.gz
PYTHON_MDIT_PY_PLUGINS_SITE = https://files.pythonhosted.org/packages/ad/a4/77a4e1be19fd9b08993c76d5e54979ac836b327754f1f5fecfed1b56cc67
PYTHON_MDIT_PY_PLUGINS_SETUP_TYPE = flit
PYTHON_MDIT_PY_PLUGINS_LICENSE = MIT
PYTHON_MDIT_PY_PLUGINS_LICENSE_FILES = LICENSE

$(eval $(python-package))
