################################################################################
#
# fswebcam
#
################################################################################

FSWEBCAM_VERSION = 20200725
FSWEBCAM_SITE = https://codeberg.org/fsphil/fswebcam.git
FSWEBCAM_SITE_METHOD = git
FSWEBCAM_LICENSE = GPL-2.0
FSWEBCAM_LICENSE_FILES = LICENSE

FSWEBCAM_DEPENDENCIES += freetype jpeg libpng gd

$(eval $(autotools-package))
