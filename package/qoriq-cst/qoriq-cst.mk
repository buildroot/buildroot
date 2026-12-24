################################################################################
#
# qoriq-cst
#
################################################################################

QORIQ_CST_VERSION = c9ef0e6fd7edbcc99515ffd2770acf22dd9272cc
QORIQ_CST_SITE = $(call github,nxp-qoriq,cst,$(QORIQ_CST_VERSION))
QORIQ_CST_LICENSE = BSD-3-Clause
QORIQ_CST_LICENSE_FILES = LICENSE

QORIQ_CST_DEPENDENCIES = openssl
HOST_QORIQ_CST_DEPENDENCIES = host-openssl

define QORIQ_CST_BUILD_CMDS
	$(TARGET_MAKE_ENV) \
	CFLAGS="$(TARGET_CFLAGS)" \
	LDFLAGS="$(TARGET_LDFLAGS)" \
	$(MAKE) -C $(@D) \
		CC="$(TARGET_CC)" \
		LD="$(TARGET_CC)" \
		CROSS_COMPILE="$(TARGET_CROSS)"
endef

define QORIQ_CST_INSTALL_TARGET_CMDS
	$(TARGET_MAKE_ENV) $(MAKE) -C $(@D) \
		MANPAGE="" DESTDIR=$(TARGET_DIR) install
endef

define HOST_QORIQ_CST_BUILD_CMDS
	$(HOST_MAKE_ENV) \
	CFLAGS="$(HOST_CFLAGS)" \
	LDFLAGS="$(HOST_LDFLAGS)" \
	$(MAKE) -C $(@D) \
		CC="$(HOSTCC)" \
		LD="$(HOSTCC)" \
		CROSS_COMPILE=""
endef

define HOST_QORIQ_CST_INSTALL_CMDS
	$(HOST_MAKE_ENV) $(MAKE) -C $(@D) \
		MANPAGE="" DESTDIR=$(HOST_DIR) install
endef

$(eval $(generic-package))
$(eval $(host-generic-package))
