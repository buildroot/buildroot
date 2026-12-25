################################################################################
#
# cpcd
#
################################################################################

CPCD_VERSION = 4.9.1
CPCD_SITE = $(call github,SiliconLabsSoftware,cpc-daemon,v$(CPCD_VERSION))
CPCD_LICENSE = Silicon Labs Master Software License Agreement (MSLA)
CPCD_LICENSE_FILES = LICENSE
CPCD_INSTALL_STAGING = YES

ifeq ($(BR2_PACKAGE_MBEDTLS),y)
CPCD_DEPENDENCIES += mbedtls
CPCD_CONF_OPTS += -DENABLE_ENCRYPTION=ON
else
CPCD_CONF_OPTS += -DENABLE_ENCRYPTION=OFF
endif

define CPCD_INSTALL_INIT_SYSTEMD
	$(INSTALL) -D -m 0644 $(@D)/cpcd.service \
		$(TARGET_DIR)/usr/lib/systemd/system/cpcd.service
endef

$(eval $(cmake-package))
