################################################################################
#
# binwalk
#
################################################################################

BINWALK_VERSION = 3.1.0
BINWALK_SITE = $(call github,ReFirmLabs,binwalk,v$(BINWALK_VERSION))
BINWALK_LICENSE = MIT
BINWALK_LICENSE_FILES = LICENSE
BINWALK_DEPENDENCIES = bzip2 fontconfig host-pkgconf xz
HOST_BINWALK_DEPENDENCIES = host-bzip2 host-fontconfig host-pkgconf host-xz

# Rust enables crt-static by default on musl targets, which makes ld
# demand static .a archives for liblzma, libfontconfig, and libfreetype.
ifeq ($(BR2_TOOLCHAIN_USES_MUSL):$(BR2_SHARED_LIBS),y:y)
BINWALK_CARGO_ENV += \
	CARGO_TARGET_$(call UPPERCASE,$(RUSTC_TARGET_NAME))_RUSTFLAGS="-C target-feature=-crt-static"
endif

$(eval $(cargo-package))
$(eval $(host-cargo-package))
