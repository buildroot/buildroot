################################################################################
#
# cups-filters
#
################################################################################

CUPS_FILTERS_VERSION = 2.0.1
CUPS_FILTERS_SOURCE = cups-filters-$(CUPS_FILTERS_VERSION).tar.xz
CUPS_FILTERS_SITE = https://github.com/OpenPrinting/cups-filters/releases/download/$(CUPS_FILTERS_VERSION)
CUPS_FILTERS_LICENSE = Apache-2.0 with GPL-2.0/LGPL-2.0 exception
CUPS_FILTERS_LICENSE_FILES = LICENSE NOTICE
CUPS_FILTERS_CPE_ID_VENDOR = openprinting

# 0001-rastertopclx.c-Fix-infinite-loop-caused-by-crafted-f.patch
CUPS_FILTERS_IGNORE_CVES += CVE-2025-64524

CUPS_FILTERS_DEPENDENCIES = host-pkgconf cups libcupsfilters libppd

CUPS_FILTERS_CONF_OPTS = \
	--with-cups-config=$(STAGING_DIR)/usr/bin/cups-config \
	--disable-foomatic

ifeq ($(BR2_PACKAGE_POPPLER),y)
CUPS_FILTERS_CONF_OPTS += --enable-poppler
else
CUPS_FILTERS_CONF_OPTS += --disable-poppler
endif

# Ghostscript and mutool are only used at runtime, through their
# executables.
ifeq ($(BR2_PACKAGE_GHOSTSCRIPT),y)
CUPS_FILTERS_CONF_OPTS += --enable-ghostscript
else
CUPS_FILTERS_CONF_OPTS += --disable-ghostscript
endif

ifeq ($(BR2_PACKAGE_MUPDF),y)
CUPS_FILTERS_CONF_OPTS += --enable-mutool
else
CUPS_FILTERS_CONF_OPTS += --disable-mutool
endif

$(eval $(autotools-package))
