################################################################################
#
# python-regex
#
################################################################################

PYTHON_REGEX_VERSION = 2026.11.30
PYTHON_REGEX_SOURCE = regex-$(PYTHON_REGEX_VERSION).tar.gz
PYTHON_REGEX_SITE = https://files.pythonhosted.org/packages/a2/60/19b5ec2ec57aeebbbe885ef4ee4722e135397b682380ecaf5e17fcbad068
PYTHON_REGEX_SETUP_TYPE = setuptools
PYTHON_REGEX_LICENSE = Apache-2.0
PYTHON_REGEX_LICENSE_FILES = LICENSE.txt

$(eval $(python-package))
$(eval $(host-python-package))
