################################################################################
#
# python-passlib
#
################################################################################

PYTHON_PASSLIB_VERSION = 1.9.5
PYTHON_PASSLIB_SOURCE = passlib-$(PYTHON_PASSLIB_VERSION).tar.gz
PYTHON_PASSLIB_SITE = https://files.pythonhosted.org/packages/4a/05/0c74404b2e028a949ab89eac270203dc151d3033656b60b2f71db9fea6dd
PYTHON_PASSLIB_SETUP_TYPE = hatch
PYTHON_PASSLIB_LICENSE = BSD-3-Clause
PYTHON_PASSLIB_LICENSE_FILES = LICENSE

$(eval $(python-package))
