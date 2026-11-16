################################################################################
#
# jemalloc
#
################################################################################

JEMALLOC_VERSION = 5.3.1
JEMALLOC_SOURCE = jemalloc-$(JEMALLOC_VERSION).tar.bz2
JEMALLOC_SITE = https://github.com/jemalloc/jemalloc/releases/download/$(JEMALLOC_VERSION)
JEMALLOC_LICENSE = BSD-2-Clause
JEMALLOC_LICENSE_FILES = COPYING
# 0001-Replace-std-__throw_bad_alloc.patch
JEMALLOC_AUTORECONF = YES
JEMALLOC_INSTALL_STAGING = YES
JEMALLOC_CONFIG_SCRIPTS = jemalloc-config

JEMALLOC_CFLAGS = $(TARGET_CFLAGS) -D_GNU_SOURCE

# gcc bug internal compiler error: in merge_overlapping_regs, at
# regrename.c:304. This bug is fixed since gcc 6.
ifeq ($(BR2_or1k):$(BR2_TOOLCHAIN_GCC_AT_LEAST_6),y:)
JEMALLOC_CFLAGS += -O0
endif

JEMALLOC_CONF_ENV += CFLAGS="$(JEMALLOC_CFLAGS)"

ifeq ($(BR2_PACKAGE_JEMALLOC_PROF),y)
JEMALLOC_CONF_OPTS += --enable-prof
ifeq ($(BR2_PACKAGE_LIBUNWIND),y)
JEMALLOC_CONF_OPTS += --enable-prof-libunwind
JEMALLOC_DEPENDENCIES += libunwind
else
JEMALLOC_CONF_OPTS += --disable-prof-libunwind
endif
else
JEMALLOC_CONF_OPTS += --disable-prof
endif

$(eval $(autotools-package))
$(eval $(host-autotools-package))
