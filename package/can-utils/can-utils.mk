################################################################################
#
# can-utils
#
################################################################################

CAN_UTILS_VERSION = 2026.12
CAN_UTILS_SITE = $(call github,linux-can,can-utils,v$(CAN_UTILS_VERSION))
CAN_UTILS_LICENSE = BSD-3-Clause or GPL-2.0
CAN_UTILS_LICENSE_FILES = LICENSES/BSD-3-Clause LICENSES/GPL-2.0-only.txt
CAN_UTILS_DEPENDENCIES = host-pkgconf

ifeq ($(BR2_PACKAGE_GPSD),y)
CAN_UTILS_DEPENDENCIES += gpsd
CAN_UTILS_CONF_OPTS += -DENABLE_GPS=ON
else
CAN_UTILS_CONF_OPTS += -DENABLE_GPS=OFF
endif

$(eval $(cmake-package))
