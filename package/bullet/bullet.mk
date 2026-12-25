################################################################################
#
# bullet
#
################################################################################

BULLET_VERSION = 3.25
BULLET_SITE = $(call github,bulletphysics,bullet3,$(BULLET_VERSION))
BULLET_INSTALL_STAGING = YES
BULLET_LICENSE = Zlib
BULLET_LICENSE_FILES = LICENSE.txt

BULLET_CONF_OPTS = -DBUILD_UNIT_TESTS=OFF

# Extras need dlfcn.h and NPTL (pthread_barrier_init). The demos link
# against the extras, and the extras need the demo libraries:
# https://github.com/bulletphysics/bullet3/issues/3143
ifeq ($(BR2_STATIC_LIBS):$(BR2_TOOLCHAIN_HAS_THREADS_NPTL),:y)
BULLET_CONF_OPTS += -DBUILD_EXTRAS=ON
else
BULLET_CONF_OPTS += -DBUILD_EXTRAS=OFF -DBUILD_BULLET2_DEMOS=OFF
endif

BULLET_CXXFLAGS = $(TARGET_CXXFLAGS)

ifneq ($(BR2_TOOLCHAIN_HAS_GCC_BUG_85180)$(BR2_TOOLCHAIN_HAS_GCC_BUG_101952),)
BULLET_CXXFLAGS += -O0
endif

BULLET_CONF_OPTS += -DCMAKE_CXX_FLAGS="$(BULLET_CXXFLAGS)"

$(eval $(cmake-package))
