################################################################################
#
# python-zc-lockfile
#
################################################################################

PYTHON_ZC_LOCKFILE_VERSION = 4.1
PYTHON_ZC_LOCKFILE_SOURCE = zc_lockfile-$(PYTHON_ZC_LOCKFILE_VERSION).tar.gz
PYTHON_ZC_LOCKFILE_SITE = https://files.pythonhosted.org/packages/f8/3f/9def84ea337e9ad911ac7b16c069d755f6b02961a297068c08f05f3c6700
PYTHON_ZC_LOCKFILE_SETUP_TYPE = setuptools
PYTHON_ZC_LOCKFILE_LICENSE = ZPL-2.1
PYTHON_ZC_LOCKFILE_LICENSE_FILES = LICENSE.txt
PYTHON_ZC_LOCKFILE_BUILD_OPTS = --skip-dependency-check

$(eval $(python-package))
