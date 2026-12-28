################################################################################
#
# fwupd
#
################################################################################

FWUPD_VERSION = 2.1.10
FWUPD_SITE = https://github.com/fwupd/fwupd/releases/download/$(FWUPD_VERSION)
FWUPD_SOURCE = fwupd-$(FWUPD_VERSION).tar.xz
FWUPD_LICENSE = LGPL-2.1+
FWUPD_LICENSE_FILES = COPYING
FWUPD_CPE_ID_VENDOR = fwupd
FWUPD_DEPENDENCIES = \
	host-pkgconf \
	host-python-jinja2 \
	libcurl \
	libglib2 \
	libusb \
	libxmlb \
	sqlite \
	xz \
	zlib \
	$(TARGET_NLS_DEPENDENCIES)

FWUPD_CONF_OPTS = \
	-Dstatic_analysis=false \
	-Dfirmware-packager=true \
	-Ddocs=disabled \
	-Dlvfs=true \
	-Dman=false \
	-Dpassim=disabled \
	-Dp2p_policy=none \
	-Dplugin_uefi_capsule_splash=false \
	-Dqubes=false \
	-Dsupported_build=enabled \
	-Dtests=false \
	-Dumockdev_tests=disabled \
	-Dmetainfo=true \
	-Dfish_completion=false \
	-Dvendor_ids_dir=/usr/share/hwdata \
	-Dvendor_metadata=false \
	-Dpython="$(HOST_DIR)/bin/python3"

ifeq ($(BR2_PACKAGE_GOBJECT_INTROSPECTION),y)
FWUPD_DEPENDENCIES += gobject-introspection
FWUPD_CONF_OPTS += -Dintrospection=enabled
else
FWUPD_CONF_OPTS += -Dintrospection=disabled
endif

ifeq ($(BR2_PACKAGE_BLUEZ5_UTILS),y)
FWUPD_DEPENDENCIES += bluez5_utils
FWUPD_CONF_OPTS += -Dbluez=enabled
else
FWUPD_CONF_OPTS += -Dbluez=disabled
endif

ifeq ($(BR2_PACKAGE_POLKIT),y)
FWUPD_DEPENDENCIES += polkit
FWUPD_CONF_OPTS += -Dpolkit=enabled
else
FWUPD_CONF_OPTS += -Dpolkit=disabled
endif

ifeq ($(BR2_PACKAGE_GNUTLS),y)
FWUPD_DEPENDENCIES += gnutls
FWUPD_CONF_OPTS += -Dgnutls=enabled
else
FWUPD_CONF_OPTS += -Dgnutls=disabled
endif

ifeq ($(BR2_PACKAGE_LIBDRM_AMDGPU),y)
FWUPD_DEPENDENCIES += libdrm
FWUPD_CONF_OPTS += -Dlibdrm=enabled
else
FWUPD_CONF_OPTS += -Dlibdrm=disabled
endif

ifeq ($(BR2_PACKAGE_UTIL_LINUX_LIBBLKID),y)
FWUPD_DEPENDENCIES += util-linux
FWUPD_CONF_OPTS += -Dblkid=enabled
else
FWUPD_CONF_OPTS += -Dblkid=disabled
endif

ifeq ($(BR2_PACKAGE_VALGRIND),y)
FWUPD_DEPENDENCIES += valgrind
FWUPD_CONF_OPTS += -Dvalgrind=enabled
else
FWUPD_CONF_OPTS += -Dvalgrind=disabled
endif

ifeq ($(BR2_i386)$(BR2_x86_64),y)
FWUPD_CONF_OPTS += -Dhsi=enabled
else
FWUPD_CONF_OPTS += -Dhsi=disabled
endif

ifeq ($(BR2_PACKAGE_LIBMBIM)$(BR2_PACKAGE_LIBQMI)$(BR2_PACKAGE_MODEM_MANAGER),yyy)
FWUPD_DEPENDENCIES += libmbim libqmi modem-manager
FWUPD_CONF_OPTS += -Dplugin_modem_manager=enabled
else
FWUPD_CONF_OPTS += -Dplugin_modem_manager=disabled
endif

ifeq ($(BR2_PACKAGE_LIBMNL),y)
FWUPD_DEPENDENCIES += libmnl
FWUPD_CONF_OPTS += -Dlibmnl=enabled
else
FWUPD_CONF_OPTS += -Dlibmnl=disabled
endif

ifeq ($(BR2_PACKAGE_OPENSSL),y)
FWUPD_DEPENDENCIES += openssl
FWUPD_CONF_OPTS += -Dopenssl=enabled
else
FWUPD_CONF_OPTS += -Dopenssl=disabled
endif

ifeq ($(BR2_PACKAGE_READLINE),y)
FWUPD_DEPENDENCIES += readline
FWUPD_CONF_OPTS += -Dreadline=enabled
else
FWUPD_CONF_OPTS += -Dreadline=disabled
endif

# The tpm plugin is built automatically if tss2-esys is found
ifeq ($(BR2_PACKAGE_TPM2_TSS),y)
FWUPD_DEPENDENCIES += tpm2-tss
endif

ifeq ($(BR2_PACKAGE_SYSTEMD),y)
FWUPD_DEPENDENCIES += systemd
FWUPD_CONF_OPTS += -Dsystemd=enabled -Dlogind=enabled
else
FWUPD_CONF_OPTS += -Dsystemd=disabled -Dlogind=disabled
endif

ifeq ($(BR2_PACKAGE_FWUPD_EFI),y)
FWUPD_DEPENDENCIES += fwupd-efi
FWUPD_CONF_OPTS += -Defi_binary=true
else
FWUPD_CONF_OPTS += -Defi_binary=false
endif

ifeq ($(BR2_PACKAGE_BASH_COMPLETION),y)
FWUPD_DEPENDENCIES += bash-completion
FWUPD_CONF_OPTS += -Dbash_completion=true
else
FWUPD_CONF_OPTS += -Dbash_completion=false
endif

$(eval $(meson-package))
