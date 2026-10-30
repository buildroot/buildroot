################################################################################
#
# cups-browsed
#
################################################################################

CUPS_BROWSED_VERSION = 2.1.1
CUPS_BROWSED_SOURCE = cups-browsed-$(CUPS_BROWSED_VERSION).tar.xz
CUPS_BROWSED_SITE = https://github.com/OpenPrinting/cups-browsed/releases/download/$(CUPS_BROWSED_VERSION)
CUPS_BROWSED_LICENSE = Apache-2.0 with GPL-2.0/LGPL-2.0 exception
CUPS_BROWSED_LICENSE_FILES = LICENSE NOTICE
CUPS_BROWSED_CPE_ID_VENDOR = openprinting
CUPS_BROWSED_DEPENDENCIES = host-pkgconf cups libcupsfilters libppd libglib2

CUPS_BROWSED_CONF_OPTS = \
	--with-cups-config=$(STAGING_DIR)/usr/bin/cups-config \
	--without-rcdir

ifeq ($(BR2_PACKAGE_AVAHI_LIBAVAHI_CLIENT),y)
CUPS_BROWSED_CONF_OPTS += --enable-avahi
CUPS_BROWSED_DEPENDENCIES += avahi
else
CUPS_BROWSED_CONF_OPTS += --disable-avahi
endif

define CUPS_BROWSED_INSTALL_INIT_SYSV
	$(INSTALL) -D -m 0755 package/cups-browsed/S82cups-browsed \
		$(TARGET_DIR)/etc/init.d/S82cups-browsed
endef

define CUPS_BROWSED_INSTALL_INIT_SYSTEMD
	$(INSTALL) -D -m 0644 $(@D)/daemon/cups-browsed.service \
		$(TARGET_DIR)/usr/lib/systemd/system/cups-browsed.service
endef

$(eval $(autotools-package))
