################################################################################
#
# rpm
#
################################################################################

RPM_VERSION_MAJOR = 4.20
RPM_VERSION = $(RPM_VERSION_MAJOR).1
RPM_SOURCE = rpm-$(RPM_VERSION).tar.bz2
RPM_SITE = http://ftp.rpm.org/releases/rpm-$(RPM_VERSION_MAJOR).x
RPM_DEPENDENCIES = \
	host-pkgconf \
	file \
	libarchive \
	lua \
	popt \
	zlib
RPM_LICENSE = GPL-2.0 or LGPL-2.0 (library only)
RPM_LICENSE_FILES = COPYING
RPM_CPE_ID_VENDOR = rpm
RPM_SELINUX_MODULES = rpm

RPM_CONF_OPTS = \
	-DENABLE_ASAN=OFF \
	-DENABLE_BDB_RO=OFF \
	-DENABLE_CUTF8=ON \
	-DENABLE_NDB=ON \
	-DENABLE_OPENMP=OFF \
	-DENABLE_TESTSUITE=OFF \
	-DENABLE_UBSAN=OFF \
	-DENABLE_WERROR=OFF \
	-DWITH_DOXYGEN=OFF \
	-DWITH_FAPOLICYD=OFF \
	-DWITH_FSVERITY=OFF \
	-DWITH_IMAEVM=OFF \
	-DWITH_SEQUOIA=OFF

# check_function_exists fstatat linkcheck issues (sh4-buildroot-linux-uclibc)
ifeq ($(BR2_TOOLCHAIN_USES_UCLIBC),y)
RPM_CONF_OPTS += -DHAVE_FSTATAT=ON
endif

ifeq ($(BR2_PACKAGE_ACL),y)
RPM_DEPENDENCIES += acl
RPM_CONF_OPTS += -DWITH_ACL=ON
else
RPM_CONF_OPTS += -DWITH_ACL=OFF
endif

ifeq ($(BR2_PACKAGE_AUDIT),y)
RPM_DEPENDENCIES += audit
RPM_CONF_OPTS += -DWITH_AUDIT=ON
else
RPM_CONF_OPTS += -DWITH_AUDIT=OFF
endif

ifeq ($(BR2_PACKAGE_BZIP2),y)
RPM_DEPENDENCIES += bzip2
RPM_CONF_OPTS += -DWITH_BZIP2=ON
else
RPM_CONF_OPTS += -DWITH_BZIP2=OFF
endif

ifeq ($(BR2_PACKAGE_DBUS),y)
RPM_DEPENDENCIES += dbus
RPM_CONF_OPTS += -DENABLE_PLUGINS=ON
RPM_CONF_OPTS += -DWITH_DBUS=ON
else
RPM_CONF_OPTS += -DENABLE_PLUGINS=OFF
RPM_CONF_OPTS += -DWITH_DBUS=OFF
endif

ifeq ($(BR2_PACKAGE_ELFUTILS),y)
RPM_DEPENDENCIES += elfutils
RPM_CONF_OPTS += \
	-DWITH_LIBDW=ON \
	-DWITH_LIBELF=ON
else
RPM_CONF_OPTS += \
	-DWITH_LIBDW=OFF \
	-DWITH_LIBELF=OFF
endif

ifeq ($(BR2_PACKAGE_LIBCAP),y)
RPM_DEPENDENCIES += libcap
RPM_CONF_OPTS += -DWITH_CAP=ON
else
RPM_CONF_OPTS += -DWITH_CAP=OFF
endif

ifeq ($(BR2_PACKAGE_LIBGCRYPT),y)
RPM_DEPENDENCIES += libgcrypt
RPM_CONF_OPTS += -DWITH_OPENSSL=OFF
else
RPM_DEPENDENCIES += openssl
RPM_CONF_OPTS += -DWITH_OPENSSL=ON
endif

ifeq ($(BR2_PACKAGE_LIBICONV),y)
RPM_DEPENDENCIES += libiconv
RPM_CONF_OPTS += -DWITH_ICONV=ON
else
RPM_CONF_OPTS += -DWITH_ICONV=OFF
endif

ifeq ($(BR2_PACKAGE_LIBSELINUX),y)
RPM_DEPENDENCIES += libselinux
RPM_CONF_OPTS += -DWITH_SELINUX=ON
else
RPM_CONF_OPTS += -DWITH_SELINUX=OFF
endif

ifeq ($(BR2_PACKAGE_PYTHON3),y)
RPM_DEPENDENCIES += python3
RPM_CONF_OPTS += -DENABLE_PYTHON=ON
# Pass some magic python variables so that cmake's FindPython module
# (which runs in host-python and would normally return host-python
# site-packages as install path) correctly uses the target python tree structure.
# This is similar to what pkg-python.mk does for our python package infra.
# Passing the build dir into _PYTHON_PROJECT_BASE is essentially a hack to
# make python choose the cross-building path when loading sysconfigdata.
# (The exact path given here is not actually relevant, for this purpose the
# variable acts as a switch. OE passes the package's build dir, so
# we just do that as well)
RPM_CONF_ENV = \
	_PYTHON_PROJECT_BASE=$(RPM_BUILDDIR) \
	_PYTHON_SYSCONFIGDATA_NAME=$(PKG_PYTHON_SYSCONFIGDATA_NAME) \
	_PYTHON_SYSCONFIGDATA_PATH=$(PYTHON3_PATH) \
	PYTHONNOUSERSITE=1
else
RPM_CONF_OPTS += -DENABLE_PYTHON=OFF
endif

ifeq ($(BR2_PACKAGE_READLINE),y)
RPM_DEPENDENCIES += readline
RPM_CONF_OPTS += -DWITH_READLINE=ON
else
RPM_CONF_OPTS += -DWITH_READLINE=OFF
endif

ifeq ($(BR2_PACKAGE_SQLITE),y)
RPM_DEPENDENCIES += sqlite
RPM_CONF_OPTS += -DENABLE_SQLITE=ON
else
RPM_CONF_OPTS += -DENABLE_SQLITE=OFF
endif

ifeq ($(BR2_PACKAGE_XZ),y)
RPM_DEPENDENCIES += xz
RPM_CONF_OPTS += -DWITH_LIBLZMA=ON
else
RPM_CONF_OPTS += -DWITH_LIBLZMA=OFF
endif

ifeq ($(BR2_PACKAGE_ZSTD),y)
RPM_DEPENDENCIES += zstd
RPM_CONF_OPTS += -DWITH_ZSTD=ON
else
RPM_CONF_OPTS += -DWITH_ZSTD=OFF
endif

ifeq ($(BR2_SYSTEM_ENABLE_NLS),y)
RPM_DEPENDENCIES += $(TARGET_NLS_DEPENDENCIES)
RPM_CONF_OPTS += -DENABLE_NLS=ON
else
RPM_CONF_OPTS += -DENABLE_NLS=OFF
endif

$(eval $(cmake-package))
