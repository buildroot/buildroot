################################################################################
#
# python-opentelemetry-api
#
################################################################################

PYTHON_OPENTELEMETRY_API_VERSION = 1.46.1
PYTHON_OPENTELEMETRY_API_SOURCE = opentelemetry_api-$(PYTHON_OPENTELEMETRY_API_VERSION).tar.gz
PYTHON_OPENTELEMETRY_API_SITE = https://files.pythonhosted.org/packages/7d/b0/99de1d44362c8cafb4ea383f28274fd5af2c06ca538983c912e1f9a6ec67
PYTHON_OPENTELEMETRY_API_SETUP_TYPE = hatch
PYTHON_OPENTELEMETRY_API_LICENSE = Apache-2.0
PYTHON_OPENTELEMETRY_API_LICENSE_FILES = LICENSE

$(eval $(python-package))
