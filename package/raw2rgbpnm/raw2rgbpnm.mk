################################################################################
#
# raw2rgbpnm
#
################################################################################

RAW2RGBPNM_SITE = https://gitlab.freedesktop.org/camera/raw2rgbpnm
RAW2RGBPNM_SITE_METHOD = git
RAW2RGBPNM_VERSION = 51747111871456a3926ef46bbc60449f1fd90e40

RAW2RGBPNM_LICENSE = GPL-2.0-only
RAW2RGBPNM_LICENSE_FILES = LICENSE

$(eval $(meson-package))
