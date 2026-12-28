################################################################################
#
# gst1-shark
#
################################################################################

GST1_SHARK_VERSION = 0.9.1
GST1_SHARK_SITE = $(call github,RidgeRun,gst-shark,v$(GST1_SHARK_VERSION))

GST1_SHARK_LICENSE = LGPL-2.1+
GST1_SHARK_LICENSE_FILES = COPYING

GST1_SHARK_DEPENDENCIES = host-pkgconf gstreamer1 gst1-plugins-base
GST1_SHARK_CONF_OPTS = \
	-Denable-plotting=disabled \
	-Denable-docs=false \
	-Denable-tests=false

$(eval $(meson-package))
