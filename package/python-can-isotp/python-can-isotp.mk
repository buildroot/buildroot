################################################################################
#
# python-can-isotp
#
################################################################################

PYTHON_CAN_ISOTP_VERSION = 2.0.7
PYTHON_CAN_ISOTP_SOURCE = can_isotp-$(PYTHON_CAN_ISOTP_VERSION).tar.gz
PYTHON_CAN_ISOTP_SITE = https://files.pythonhosted.org/packages/79/29/5a4bfa625254686ee2e6ce4e54530956d62af6e995b0588916b4caae4dc3
PYTHON_CAN_ISOTP_SETUP_TYPE = setuptools
PYTHON_CAN_ISOTP_LICENSE = MIT
PYTHON_CAN_ISOTP_LICENSE_FILES = LICENSE.txt

$(eval $(python-package))
