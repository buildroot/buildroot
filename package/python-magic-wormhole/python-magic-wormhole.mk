################################################################################
#
# python-magic-wormhole
#
################################################################################

PYTHON_MAGIC_WORMHOLE_VERSION = 0.25.0
PYTHON_MAGIC_WORMHOLE_SOURCE = magic_wormhole-$(PYTHON_MAGIC_WORMHOLE_VERSION).tar.gz
PYTHON_MAGIC_WORMHOLE_SITE = https://files.pythonhosted.org/packages/67/86/df9282587dfab5cc4d198b3810b9c2ff8ee67849fee6be989101dd20e559
PYTHON_MAGIC_WORMHOLE_SETUP_TYPE = setuptools
PYTHON_MAGIC_WORMHOLE_LICENSE = MIT
PYTHON_MAGIC_WORMHOLE_LICENSE_FILES = LICENSE
PYTHON_MAGIC_WORMHOLE_CPE_ID_VENDOR = magic_wormhole_project
PYTHON_MAGIC_WORMHOLE_CPE_ID_PRODUCT = magic_wormhole
PYTHON_MAGIC_WORMHOLE_DEPENDENCIES = host-python-versioneer

$(eval $(python-package))
