################################################################################
#
# python-jc
#
################################################################################

PYTHON_JC_VERSION = 1.26.3
PYTHON_JC_SOURCE = jc-$(PYTHON_JC_VERSION).tar.gz
PYTHON_JC_SITE = https://files.pythonhosted.org/packages/6a/df/91be8b7fd6b3aa4d178680b7863e6562d544f93c30395db4212901fd0472
PYTHON_JC_SETUP_TYPE = setuptools
PYTHON_JC_LICENSE = MIT, BSD-3-Clause (bundled pbPlist)
PYTHON_JC_LICENSE_FILES = LICENSE.md

$(eval $(python-package))
