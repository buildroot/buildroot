################################################################################
#
# python-beniget
#
################################################################################

PYTHON_BENIGET_VERSION = 0.5.1
PYTHON_BENIGET_SOURCE = beniget-$(PYTHON_BENIGET_VERSION).tar.gz
PYTHON_BENIGET_SITE = https://files.pythonhosted.org/packages/ec/d3/14f987e83301a794f8fd3217942cafe3a9ec1440c8dd2882f9255fec642d
PYTHON_BENIGET_SETUP_TYPE = setuptools
PYTHON_BENIGET_LICENSE = BSD-3-Clause
PYTHON_BENIGET_LICENSE_FILES = LICENSE
HOST_PYTHON_BENIGET_DEPENDENCIES = host-python-gast

$(eval $(host-python-package))
