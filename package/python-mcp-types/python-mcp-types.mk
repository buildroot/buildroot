################################################################################
#
# python-mcp-types
#
################################################################################

# python-mcp requires the exact same version of python-mcp-types.
PYTHON_MCP_TYPES_VERSION = 2.3.0
PYTHON_MCP_TYPES_SOURCE = mcp_types-$(PYTHON_MCP_TYPES_VERSION).tar.gz
PYTHON_MCP_TYPES_SITE = https://files.pythonhosted.org/packages/9e/2d/7c251e34207f6c51000312fc8839111ac45cfe02023f90b44e7f1051dd8e
PYTHON_MCP_TYPES_SETUP_TYPE = hatch
PYTHON_MCP_TYPES_LICENSE = MIT
PYTHON_MCP_TYPES_LICENSE_FILES = LICENSE
PYTHON_MCP_TYPES_DEPENDENCIES = host-python-uv-dynamic-versioning

$(eval $(python-package))
