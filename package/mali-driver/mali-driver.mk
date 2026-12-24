################################################################################
#
# mali-driver
#
################################################################################

MALI_DRIVER_VERSION = fd0865346db356f08295df49f96ce0df47ccdd2f
MALI_DRIVER_SITE = $(call github,bootlin,mali-driver,$(MALI_DRIVER_VERSION))
MALI_DRIVER_DEPENDENCIES = linux
MALI_DRIVER_LICENSE = GPL-2.0
MALI_DRIVER_LICENSE_FILES = LICENSE
MALI_DRIVER_MODULE_SUBDIRS = r8p0/drivers/gpu/arm/midgard

# Panfrost drives the same GPUs
define MALI_DRIVER_LINUX_CONFIG_FIXUPS
	$(call KCONFIG_DISABLE_OPT,CONFIG_DRM_PANFROST)
endef

$(eval $(kernel-module))
$(eval $(generic-package))
