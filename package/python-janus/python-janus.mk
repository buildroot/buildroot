################################################################################
#
# python-janus
#
################################################################################

PYTHON_JANUS_VERSION = 2.1.1
PYTHON_JANUS_SOURCE = janus-$(PYTHON_JANUS_VERSION).tar.gz
PYTHON_JANUS_SITE = https://files.pythonhosted.org/packages/d9/6f/f212129ac9beb2cc4a5a339368e499cdf62a4d5a5edce5050860d2914b7d
PYTHON_JANUS_SETUP_TYPE = pep517
PYTHON_JANUS_LICENSE = Apache-2.0
PYTHON_JANUS_LICENSE_FILES = LICENSE
PYTHON_JANUS_DEPENDENCIES = host-python-uv-build

$(eval $(python-package))
