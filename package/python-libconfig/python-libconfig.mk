################################################################################
#
# python-libconfig
#
################################################################################

PYTHON_LIBCONFIG_VERSION = 0.2.2
PYTHON_LIBCONFIG_SITE = $(call github,cnangel,python-libconfig,v$(PYTHON_LIBCONFIG_VERSION))

PYTHON_LIBCONFIG_LICENSE = BSD-3-Clause
PYTHON_LIBCONFIG_LICENSE_FILES = debian/copyright

PYTHON_LIBCONFIG_SETUP_TYPE = setuptools

PYTHON_LIBCONFIG_DEPENDENCIES = libconfig boost

define PYTHON_LIBCONFIG_FIX_SETUP
	$(SED) 's@"/usr/@"$(STAGING_DIR)/usr/@g' \
		-e 's@"/opt/@"$(STAGING_DIR)/opt/@g' \
		-e 's@boost_python37@boost_python$(subst .,,$(PYTHON3_VERSION_MAJOR))@' \
		$(@D)/setup.py
endef
PYTHON_LIBCONFIG_POST_PATCH_HOOKS += PYTHON_LIBCONFIG_FIX_SETUP

$(eval $(python-package))
