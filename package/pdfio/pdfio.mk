################################################################################
#
# pdfio
#
################################################################################

PDFIO_VERSION = 1.6.6
PDFIO_SITE = https://github.com/michaelrsweet/pdfio/releases/download/v$(PDFIO_VERSION)
PDFIO_LICENSE = Apache-2.0 with GPL-2.0/LGPL-2.0 exception
PDFIO_LICENSE_FILES = LICENSE NOTICE
PDFIO_CPE_ID_VENDOR = msweet
PDFIO_INSTALL_STAGING = YES
PDFIO_DEPENDENCIES = host-pkgconf zlib

ifeq ($(BR2_PACKAGE_LIBPNG),y)
PDFIO_CONF_OPTS += --enable-libpng
PDFIO_DEPENDENCIES += libpng
else
PDFIO_CONF_OPTS += --disable-libpng
endif

$(eval $(autotools-package))
