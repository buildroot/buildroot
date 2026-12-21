################################################################################
#
# lua-lsdbus
#
################################################################################

LUA_LSDBUS_VERSION = 1.0.0
LUA_LSDBUS_SITE = $(call github,kmarkus,lsdbus,$(LUA_LSDBUS_VERSION))
LUA_LSDBUS_DEPENDENCIES = luainterpreter systemd
LUA_LSDBUS_LICENSE = LGPL-2.1
LUA_LSDBUS_LICENSE_FILES = COPYING

ifeq ($(BR2_PACKAGE_LUA_COMPAT53),y)
LUA_LSDBUS_DEPENDENCIES += lua-compat53
endif

LUA_LSDBUS_CONF_OPTS = -DUSE_MXML=OFF -DUSE_EXPAT=ON -DLSDBUS_VERSION=$(LUA_LSDBUS_VERSION)

$(eval $(cmake-package))
