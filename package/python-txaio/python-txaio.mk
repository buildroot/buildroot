################################################################################
#
# python-txaio
#
################################################################################

PYTHON_TXAIO_VERSION = 26.11.1
PYTHON_TXAIO_SOURCE = txaio-$(PYTHON_TXAIO_VERSION).tar.gz
PYTHON_TXAIO_SITE = https://files.pythonhosted.org/packages/82/26/c253124dde1852627af0c9d2023bae3254a8ee6637a2c91be8d222a007c3
PYTHON_TXAIO_LICENSE = MIT
PYTHON_TXAIO_LICENSE_FILES = LICENSE
PYTHON_TXAIO_SETUP_TYPE = hatch

$(eval $(python-package))
