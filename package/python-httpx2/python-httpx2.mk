################################################################################
#
# python-httpx2
#
################################################################################

PYTHON_HTTPX2_VERSION = 2.17.0
PYTHON_HTTPX2_SOURCE = httpx2-$(PYTHON_HTTPX2_VERSION).tar.gz
PYTHON_HTTPX2_SITE = https://files.pythonhosted.org/packages/65/39/26097287d6ff579ce0e74e5d2e0559bc38cbfe193aa6b816d922ae8ec4c2
PYTHON_HTTPX2_SETUP_TYPE = hatch
PYTHON_HTTPX2_LICENSE = BSD-3-Clause
PYTHON_HTTPX2_LICENSE_FILES = LICENSE.md
PYTHON_HTTPX2_DEPENDENCIES = \
	host-python-hatch-fancy-pypi-readme \
	host-python-uv-dynamic-versioning

$(eval $(python-package))
