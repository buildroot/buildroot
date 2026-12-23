################################################################################
#
# python-dateutil
#
################################################################################

PYTHON_DATEUTIL_VERSION = 4.0.0
PYTHON_DATEUTIL_SOURCE = python_dateutil-$(PYTHON_DATEUTIL_VERSION).tar.gz
PYTHON_DATEUTIL_SITE = https://files.pythonhosted.org/packages/18/39/b3927f3616f6223832f9b760e4208e8a7c7e1dea2b4d9ad7d32a5d214c3a
PYTHON_DATEUTIL_SETUP_TYPE = hatch
PYTHON_DATEUTIL_LICENSE = Apache-2.0, BSD-3-Clause
PYTHON_DATEUTIL_LICENSE_FILES = AUTHORS.md LICENSE
PYTHON_DATEUTIL_DEPENDENCIES = host-python-hatch-fancy-pypi-readme host-python-hatch-vcs

$(eval $(python-package))
