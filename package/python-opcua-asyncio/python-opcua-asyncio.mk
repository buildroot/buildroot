################################################################################
#
# python-opcua-asyncio
#
################################################################################

PYTHON_OPCUA_ASYNCIO_VERSION = 2.2.0
PYTHON_OPCUA_ASYNCIO_SOURCE = asyncua-$(PYTHON_OPCUA_ASYNCIO_VERSION).tar.gz
PYTHON_OPCUA_ASYNCIO_SITE = https://files.pythonhosted.org/packages/1e/53/cc3a5f62988da737a592e2a89f6666d43cacb67f90afd80eea410619d5c2
PYTHON_OPCUA_ASYNCIO_SETUP_TYPE = hatch
PYTHON_OPCUA_ASYNCIO_LICENSE = LGPL-3.0+
PYTHON_OPCUA_ASYNCIO_LICENSE_FILES = COPYING
PYTHON_OPCUA_ASYNCIO_CPE_ID_VENDOR = freeopcua
PYTHON_OPCUA_ASYNCIO_CPE_ID_PRODUCT = opcua-asyncio

$(eval $(python-package))
