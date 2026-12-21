################################################################################
#
# hare-dbus
#
################################################################################

HARE_DBUS_VERSION = c4bb7a9222be98ef8b31e24a3ac684a8e9e1582c
HARE_DBUS_SITE_METHOD = git
HARE_DBUS_SITE = https://git.sr.ht/~whynothugo/hare-dbus
HARE_DBUS_LICENSE = MIT
HARE_DBUS_LICENSE_FILES = LICENCE
HARE_DBUS_INSTALL_STAGING = YES
HARE_DBUS_DEPENDENCIES = hare-ev hare-xml

$(eval $(hare-package))
