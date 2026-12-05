################################################################################
#
# libopenh264
#
################################################################################

LIBOPENH264_VERSION = 2.7.0
LIBOPENH264_SITE = $(call github,cisco,openh264,v$(LIBOPENH264_VERSION))
LIBOPENH264_LICENSE = BSD-2-Clause
LIBOPENH264_LICENSE_FILES = LICENSE
LIBOPENH264_CPE_ID_VENDOR = cisco
LIBOPENH264_CPE_ID_PRODUCT = openh264
LIBOPENH264_INSTALL_STAGING = YES

ifeq ($(BR2_i386)$(BR2_x86_64),y)
LIBOPENH264_DEPENDENCIES += host-nasm
endif

$(eval $(meson-package))
