################################################################################
#
# python-jsonmodels
#
################################################################################

PYTHON_JSONMODELS_VERSION = 2.9.1
PYTHON_JSONMODELS_SOURCE = jsonmodels-$(PYTHON_JSONMODELS_VERSION).tar.gz
PYTHON_JSONMODELS_SITE = https://files.pythonhosted.org/packages/f3/b8/b637379262bc4fdf55c1823899403bfd31b6c6ea12a0f309d4116ab44ecc
PYTHON_JSONMODELS_SETUP_TYPE = hatch
PYTHON_JSONMODELS_LICENSE = BSD-3-Clause
PYTHON_JSONMODELS_LICENSE_FILES = LICENSE

$(eval $(python-package))
