################################################################################
#
# python-bitarray
#
################################################################################

PYTHON_BITARRAY_VERSION = 3.12.5
PYTHON_BITARRAY_SOURCE = bitarray-$(PYTHON_BITARRAY_VERSION).tar.gz
PYTHON_BITARRAY_SITE = https://files.pythonhosted.org/packages/a2/c5/e1afced8641a0cf4ecc0052f9d82d4c38393762ea6f6ac5f11badd210da7
PYTHON_BITARRAY_SETUP_TYPE = setuptools
PYTHON_BITARRAY_LICENSE = Python-2.0
PYTHON_BITARRAY_LICENSE_FILES = LICENSE

$(eval $(python-package))
