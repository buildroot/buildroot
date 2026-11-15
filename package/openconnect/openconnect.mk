################################################################################
#
# openconnect
#
################################################################################

OPENCONNECT_VERSION = 9.21
OPENCONNECT_SITE = https://www.infradead.org/openconnect/download
OPENCONNECT_DEPENDENCIES = \
	host-pkgconf \
	libxml2 \
	zlib \
	$(TARGET_NLS_DEPENDENCIES)
OPENCONNECT_LICENSE = LGPL-2.1
OPENCONNECT_LICENSE_FILES = COPYING.LGPL
OPENCONNECT_CPE_ID_VENDOR = infradead
OPENCONNECT_CONF_OPTS = \
	--disable-dsa-tests \
	--with-vpnc-script=/etc/vpnc/vpnc-script \
	--without-java

# LibreSSL does not support Cisco DTLS, so test BR2_PACKAGE_LIBOPENSSL
# rather than BR2_PACKAGE_OPENSSL, which can also be libressl.
ifeq ($(BR2_PACKAGE_LIBOPENSSL),y)
OPENCONNECT_DEPENDENCIES += openssl
OPENCONNECT_CONF_OPTS += --without-gnutls --with-openssl
else ifeq ($(BR2_PACKAGE_GNUTLS),y)
OPENCONNECT_DEPENDENCIES += gnutls
OPENCONNECT_CONF_OPTS += --with-gnutls --without-openssl
endif

ifeq ($(BR2_PACKAGE_LZ4),y)
OPENCONNECT_DEPENDENCIES += lz4
OPENCONNECT_CONF_OPTS += --with-lz4
else
OPENCONNECT_CONF_OPTS += --without-lz4
endif

ifeq ($(BR2_SYSTEM_ENABLE_NLS),y)
OPENCONNECT_CONF_OPTS += --enable-nls
else
OPENCONNECT_CONF_OPTS += --disable-nls
endif

$(eval $(autotools-package))
