################################################################################
#
# python-bleak
#
################################################################################

PYTHON_BLEAK_VERSION = 3.1.0
PYTHON_BLEAK_SOURCE = bleak-$(PYTHON_BLEAK_VERSION).tar.gz
PYTHON_BLEAK_SITE = https://files.pythonhosted.org/packages/20/88/b06eabb07b6fea66af0adf3000e1e1edf48e0fd39b731b8de27a093f4f04
PYTHON_BLEAK_SETUP_TYPE = pep517
PYTHON_BLEAK_LICENSE = MIT
PYTHON_BLEAK_LICENSE_FILES = LICENSE
PYTHON_BLEAK_DEPENDENCIES = host-python-uv-build
PYTHON_BLEAK_BUILD_OPTS = --skip-dependency-check

$(eval $(python-package))
