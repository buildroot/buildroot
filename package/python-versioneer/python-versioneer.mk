################################################################################
#
# python-versioneer
#
################################################################################

PYTHON_VERSIONEER_VERSION = 0.30
PYTHON_VERSIONEER_SOURCE = versioneer-$(PYTHON_VERSIONEER_VERSION).tar.gz
PYTHON_VERSIONEER_SITE = https://files.pythonhosted.org/packages/72/74/a699f62f1d63d47e375987205bd63f02524b06447337d7443ff9cbeeff5e
PYTHON_VERSIONEER_SETUP_TYPE = setuptools
PYTHON_VERSIONEER_LICENSE = Unlicense
PYTHON_VERSIONEER_LICENSE_FILES = LICENSE

$(eval $(host-python-package))
