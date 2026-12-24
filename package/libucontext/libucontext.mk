################################################################################
#
# libucontext
#
################################################################################

LIBUCONTEXT_VERSION = 1.3.3
LIBUCONTEXT_SITE = $(call github,kaniini,libucontext,libucontext-$(LIBUCONTEXT_VERSION))
LIBUCONTEXT_LICENSE = ISC
LIBUCONTEXT_LICENSE_FILES = LICENSE
LIBUCONTEXT_INSTALL_STAGING = YES

LIBUCONTEXT_CONF_OPTS = \
	-Dfreestanding=false \
	-Dexport_unprefixed=true

# swapcontext.S branches to __retfromsyscall assuming a TOC-based
# calling convention, just like the powerpc64 assembly in musl.
ifeq ($(BR2_powerpc_power10)$(BR2_powerpc_power11),y)
LIBUCONTEXT_CFLAGS = $(TARGET_CFLAGS) -mno-pcrel
endif

$(eval $(meson-package))
