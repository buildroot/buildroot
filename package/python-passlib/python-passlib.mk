################################################################################
#
# python-passlib
#
################################################################################

PYTHON_PASSLIB_VERSION = 1.9.6
PYTHON_PASSLIB_SOURCE = passlib-$(PYTHON_PASSLIB_VERSION).tar.gz
PYTHON_PASSLIB_SITE = https://files.pythonhosted.org/packages/72/38/fed8eb065647a00f8bc603f6e55425776760a199a01e86672005da72bf10
PYTHON_PASSLIB_SETUP_TYPE = hatch
PYTHON_PASSLIB_LICENSE = BSD-3-Clause
PYTHON_PASSLIB_LICENSE_FILES = LICENSE

$(eval $(python-package))
