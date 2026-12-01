################################################################################
#
# python-boto3
#
################################################################################

PYTHON_BOTO3_VERSION = 1.44.15
PYTHON_BOTO3_SOURCE = boto3-$(PYTHON_BOTO3_VERSION).tar.gz
PYTHON_BOTO3_SITE = https://files.pythonhosted.org/packages/80/99/3d79148462a1164fce48a1df29c524123caa9b3f54aebea08ce653094483
PYTHON_BOTO3_SETUP_TYPE = setuptools
PYTHON_BOTO3_LICENSE = Apache-2.0
PYTHON_BOTO3_LICENSE_FILES = LICENSE

$(eval $(python-package))
