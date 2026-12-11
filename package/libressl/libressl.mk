################################################################################
#
# libressl
#
################################################################################

LIBRESSL_VERSION = 4.4.1
LIBRESSL_SITE = https://ftp.openbsd.org/pub/OpenBSD/LibreSSL
LIBRESSL_LICENSE = ISC (new additions), OpenSSL or SSLeay (original OpenSSL code)
LIBRESSL_LICENSE_FILES = COPYING
LIBRESSL_CPE_ID_VENDOR = openbsd
LIBRESSL_INSTALL_STAGING = YES
LIBRESSL_CONF_OPTS = -DLIBRESSL_TESTS=OFF -DOPENSSLDIR="/etc/ssl"

# Otherwise fails to build with undefined reference to
# `bn_mul_add_words' or for some aarch64 combinations (gcc/binutils/target-cpu)
# with "Error: unknown architectural extension `sha2'
ifeq ($(BR2_aarch64)$(BR2_powerpc)$(BR2_mips64)$(BR2_mips64el),y)
LIBRESSL_CONF_OPTS += -DENABLE_ASM=OFF
endif

# Avoid linking problem: "undefined reference to `__stack_chk_fail_local'"
LIBRESSL_CONF_OPTS += -DENABLE_HARDENING=OFF

ifeq ($(BR2_PACKAGE_LIBRESSL_BIN),)
define LIBRESSL_REMOVE_BIN
	$(RM) -f $(TARGET_DIR)/usr/bin/openssl
endef
LIBRESSL_POST_INSTALL_TARGET_HOOKS += LIBRESSL_REMOVE_BIN
endif

$(eval $(cmake-package))
