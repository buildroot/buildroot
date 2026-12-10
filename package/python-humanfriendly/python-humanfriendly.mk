################################################################################
#
# python-humanfriendly
#
################################################################################

PYTHON_HUMANFRIENDLY_VERSION = 10.1
PYTHON_HUMANFRIENDLY_SOURCE = humanfriendly-$(PYTHON_HUMANFRIENDLY_VERSION).tar.gz
PYTHON_HUMANFRIENDLY_SITE = https://files.pythonhosted.org/packages/af/9c/22d36cbbf9eeccdd158cffb58e8f2468471fa3e5cf04167d87665481bc92

PYTHON_HUMANFRIENDLY_LICENSE = MIT
PYTHON_HUMANFRIENDLY_LICENSE_FILES = LICENSE.txt

PYTHON_HUMANFRIENDLY_SETUP_TYPE = setuptools

$(eval $(python-package))
