################################################################################
#
# python-pysmi
#
################################################################################

PYTHON_PYSMI_VERSION = 2.0.1
PYTHON_PYSMI_SOURCE = pysmi-$(PYTHON_PYSMI_VERSION).tar.gz
PYTHON_PYSMI_SITE = https://files.pythonhosted.org/packages/12/63/f9a0a86e8778194a60a174637c399f03a7917634e88c7b8dcee243d6f6f6
PYTHON_PYSMI_SETUP_TYPE = flit
PYTHON_PYSMI_LICENSE = BSD-2-Clause
PYTHON_PYSMI_LICENSE_FILES = LICENSE.rst

$(eval $(python-package))
