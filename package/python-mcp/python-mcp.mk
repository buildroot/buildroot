################################################################################
#
# python-mcp
#
################################################################################

# python-mcp requires the exact same version of python-mcp-types.
PYTHON_MCP_VERSION = 2.3.0
PYTHON_MCP_SOURCE = mcp-$(PYTHON_MCP_VERSION).tar.gz
PYTHON_MCP_SITE = https://files.pythonhosted.org/packages/9d/8d/e0d339616f4810e9051d4aba6887afab289ab1f81875fe908b606cdfd0e3
PYTHON_MCP_SETUP_TYPE = hatch
PYTHON_MCP_LICENSE = MIT
PYTHON_MCP_LICENSE_FILES = LICENSE
PYTHON_MCP_DEPENDENCIES = host-python-uv-dynamic-versioning

$(eval $(python-package))
