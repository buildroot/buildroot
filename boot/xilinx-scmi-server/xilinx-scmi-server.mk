################################################################################
#
# xilinx-scmi-server
#
################################################################################

XILINX_SCMI_SERVER_VERSION = $(call qstrip,$(BR2_TARGET_XILINX_SCMI_SERVER_VERSION))
XILINX_SCMI_SERVER_SITE = $(call github,Xilinx,scmi-server,$(XILINX_SCMI_SERVER_VERSION))
XILINX_SCMI_SERVER_LICENSE = BSD-3-Clause
XILINX_SCMI_SERVER_LICENSE_FILES = LICENSE
XILINX_SCMI_SERVER_INSTALL_TARGET = NO

$(eval $(generic-package))
