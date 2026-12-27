################################################################################
#
# nethogs
#
################################################################################

NETHOGS_VERSION = 0.9.0
NETHOGS_SITE = $(call github,raboof,nethogs,v$(NETHOGS_VERSION))
NETHOGS_LICENSE = GPL-2.0+
NETHOGS_LICENSE_FILES = COPYING
NETHOGS_DEPENDENCIES = libpcap ncurses
NETHOGS_CONF_OPTS = -Denable-libnethogs=disabled

$(eval $(meson-package))
