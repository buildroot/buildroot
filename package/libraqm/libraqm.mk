################################################################################
#
# libraqm
#
################################################################################

LIBRAQM_VERSION = 0.11.0
LIBRAQM_SOURCE = raqm-$(LIBRAQM_VERSION).tar.xz
LIBRAQM_SITE = https://github.com/HOST-Oman/libraqm/releases/download/v$(LIBRAQM_VERSION)
LIBRAQM_LICENSE = MIT
LIBRAQM_LICENSE_FILES = COPYING
LIBRAQM_INSTALL_STAGING = YES
LIBRAQM_DEPENDENCIES = host-pkgconf freetype harfbuzz libfribidi
LIBRAQM_CONF_OPTS = \
	-Ddocs=false \
	-Dsheenbidi=false \
	-Dtests=false

$(eval $(meson-package))
