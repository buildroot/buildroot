################################################################################
#
# python-zipremove
#
################################################################################

PYTHON_ZIPREMOVE_VERSION = 0.10.0
PYTHON_ZIPREMOVE_SOURCE = zipremove-$(PYTHON_ZIPREMOVE_VERSION).tar.gz
PYTHON_ZIPREMOVE_SITE = https://files.pythonhosted.org/packages/92/30/47d65b9213f52df8a51f603cb0a2e5ef02c22172a8a17805e46c3beabb0d
PYTHON_ZIPREMOVE_SETUP_TYPE = setuptools
PYTHON_ZIPREMOVE_LICENSE = MIT
PYTHON_ZIPREMOVE_LICENSE_FILES = LICENSE.txt

$(eval $(host-python-package))
