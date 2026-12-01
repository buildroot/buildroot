################################################################################
#
# python-cloudpickle
#
################################################################################

PYTHON_CLOUDPICKLE_VERSION = 3.1.3
PYTHON_CLOUDPICKLE_SOURCE = cloudpickle-$(PYTHON_CLOUDPICKLE_VERSION).tar.gz
PYTHON_CLOUDPICKLE_SITE = https://files.pythonhosted.org/packages/59/df/0bf7ef6c2534c140bb4c3d787e1557542e50a96b393659efaa4f39f9a45a
PYTHON_CLOUDPICKLE_SETUP_TYPE = flit
PYTHON_CLOUDPICKLE_LICENSE = BSD-3-Clause
PYTHON_CLOUDPICKLE_LICENSE_FILES = LICENSE

$(eval $(python-package))
