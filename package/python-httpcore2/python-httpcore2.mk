################################################################################
#
# python-httpcore2
#
################################################################################

PYTHON_HTTPCORE2_VERSION = 2.17.0
PYTHON_HTTPCORE2_SOURCE = httpcore2-$(PYTHON_HTTPCORE2_VERSION).tar.gz
PYTHON_HTTPCORE2_SITE = https://files.pythonhosted.org/packages/ae/c2/5ceabefc58023fb8d40d16f35e389d6ce1f0641e07852e20b10a17723ada
PYTHON_HTTPCORE2_SETUP_TYPE = hatch
PYTHON_HTTPCORE2_LICENSE = BSD-3-Clause
PYTHON_HTTPCORE2_LICENSE_FILES = LICENSE.md
PYTHON_HTTPCORE2_DEPENDENCIES = \
	host-python-hatch-fancy-pypi-readme \
	host-python-uv-dynamic-versioning

$(eval $(python-package))
