################################################################################
#
# python-inflection
#
################################################################################

PYTHON_INFLECTION_VERSION = 0.6.1
PYTHON_INFLECTION_SOURCE = inflection-$(PYTHON_INFLECTION_VERSION).tar.gz
PYTHON_INFLECTION_SITE = https://files.pythonhosted.org/packages/96/7c/85712730c674063d104d4577b75e748a72ba1aa5239ff730d30c26aca8f0
PYTHON_INFLECTION_SETUP_TYPE = setuptools
PYTHON_INFLECTION_LICENSE = MIT
PYTHON_INFLECTION_LICENSE_FILES = LICENSE

$(eval $(python-package))
$(eval $(host-python-package))
