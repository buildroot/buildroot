################################################################################
#
# python-urwid
#
################################################################################

PYTHON_URWID_VERSION = 5.2.1
PYTHON_URWID_SOURCE = urwid-$(PYTHON_URWID_VERSION).tar.gz
PYTHON_URWID_SITE = https://files.pythonhosted.org/packages/85/eb/ae77bf53333a2c63cc6d321a6fc08fa8a0a4b9cb276042a1e7be8b21a900
PYTHON_URWID_LICENSE = LGPL-2.1+
PYTHON_URWID_LICENSE_FILES = COPYING
PYTHON_URWID_SETUP_TYPE = setuptools
PYTHON_URWID_DEPENDENCIES = host-python-setuptools-scm

$(eval $(python-package))
