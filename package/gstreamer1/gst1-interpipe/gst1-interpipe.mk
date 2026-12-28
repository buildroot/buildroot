################################################################################
#
# gst1-interpipe
#
################################################################################

GST1_INTERPIPE_VERSION = 1.1.10
GST1_INTERPIPE_SITE = $(call github,RidgeRun,gst-interpipe,v$(GST1_INTERPIPE_VERSION))

GST1_INTERPIPE_LICENSE = LGPL-2.1
GST1_INTERPIPE_LICENSE_FILES = COPYING

GST1_INTERPIPE_DEPENDENCIES = host-pkgconf gstreamer1 gst1-plugins-base

GST1_INTERPIPE_CONF_OPTS = \
	-Dtests=disabled \
	-Denable-gtk-doc=false

$(eval $(meson-package))
