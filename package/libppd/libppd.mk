################################################################################
#
# libppd
#
################################################################################

LIBPPD_VERSION = 2.1.1
LIBPPD_SOURCE = libppd-$(LIBPPD_VERSION).tar.xz
LIBPPD_SITE = https://github.com/OpenPrinting/libppd/releases/download/$(LIBPPD_VERSION)
LIBPPD_LICENSE = Apache-2.0 with GPL-2.0/LGPL-2.0 exception
LIBPPD_LICENSE_FILES = LICENSE NOTICE
LIBPPD_CPE_ID_VENDOR = openprinting
LIBPPD_INSTALL_STAGING = YES
LIBPPD_DEPENDENCIES = host-pkgconf cups libcupsfilters zlib

# libppd needs at least one PDF to PostScript renderer to build. They
# are only used at runtime, through their executables: like the former
# cups-filters package, always use Poppler's pdftops by default.
LIBPPD_CONF_OPTS = \
	--with-cups-config=$(STAGING_DIR)/usr/bin/cups-config \
	--enable-pdftops \
	--disable-acroread

ifeq ($(BR2_PACKAGE_GHOSTSCRIPT),y)
LIBPPD_CONF_OPTS += --enable-ghostscript
else
LIBPPD_CONF_OPTS += --disable-ghostscript
endif

ifeq ($(BR2_PACKAGE_MUPDF),y)
LIBPPD_CONF_OPTS += --enable-mutool
else
LIBPPD_CONF_OPTS += --disable-mutool
endif

ifeq ($(BR2_PACKAGE_POPPLER_UTILS)$(BR2_PACKAGE_CAIRO),yy)
LIBPPD_CONF_OPTS += --enable-pdftocairo
else
LIBPPD_CONF_OPTS += --disable-pdftocairo
endif

$(eval $(autotools-package))
