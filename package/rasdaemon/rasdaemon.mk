################################################################################
#
# rasdaemon
#
################################################################################

RASDAEMON_VERSION = 1.0.1
RASDAEMON_SITE = $(call github,mchehab,rasdaemon,v$(RASDAEMON_VERSION))
RASDAEMON_LICENSE = GPL-2.0+
RASDAEMON_LICENSE_FILES = COPYING

RASDAEMON_DEPENDENCIES = libtraceevent
# rasdaemon uses argp.h which is not provided by uclibc or musl by default.
# Use the argp-standalone package to provide this.
ifeq ($(BR2_PACKAGE_ARGP_STANDALONE),y)
RASDAEMON_DEPENDENCIES += argp-standalone
RASDAEMON_LDFLAGS += $(TARGET_LDFLAGS) $(TARGET_NLS_LIBS) -largp
endif

# workaround for static_assert on uclibc-ng < 1.0.42
RASDAEMON_CFLAGS += $(TARGET_CFLAGS) -Dstatic_assert=_Static_assert

ifeq ($(BR2_PACKAGE_SQLITE),y)
RASDAEMON_CONF_OPTS += -Dsqlite3=enabled
RASDAEMON_DEPENDENCIES += sqlite
else
RASDAEMON_CONF_OPTS += -Dsqlite3=disabled
endif

ifeq ($(BR2_PACKAGE_RASDAEMON_AER),y)
RASDAEMON_DEPENDENCIES += pciutils
RASDAEMON_CONF_OPTS += -Daer=enabled
else
RASDAEMON_CONF_OPTS += -Daer=disabled
endif

define RASDAEMON_INSTALL_INIT_SYSV
	$(INSTALL) -m 0755 -D package/rasdaemon/S95rasdaemon \
		$(TARGET_DIR)/etc/init.d/S95rasdaemon
endef

$(eval $(meson-package))
