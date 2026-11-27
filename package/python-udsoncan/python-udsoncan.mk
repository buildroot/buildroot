################################################################################
#
# python-udsoncan
#
################################################################################

PYTHON_UDSONCAN_VERSION = 1.26.1
PYTHON_UDSONCAN_SOURCE = udsoncan-$(PYTHON_UDSONCAN_VERSION).tar.gz
PYTHON_UDSONCAN_SITE = https://files.pythonhosted.org/packages/b1/8e/7d0a876681f1578711c96a2996b114fd77d4a5786a9f00f440bc8655269a
PYTHON_UDSONCAN_SETUP_TYPE = setuptools
PYTHON_UDSONCAN_LICENSE = MIT
PYTHON_UDSONCAN_LICENSE_FILES = LICENSE.txt

$(eval $(python-package))
