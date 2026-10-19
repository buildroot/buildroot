################################################################################
#
# tcllib
#
################################################################################

TCLLIB_VERSION = 2.0
TCLLIB_SOURCE = tcllib-$(TCLLIB_VERSION).tar.xz
TCLLIB_SITE = https://downloads.sourceforge.net/project/tcllib/tcllib/$(TCLLIB_VERSION)
TCLLIB_LICENSE = TCL
TCLLIB_LICENSE_FILES = license.terms
TCLLIB_DEPENDENCIES = host-tcl
TCLLIB_CONF_ENV = ac_cv_path_tclsh="$(HOST_DIR)/bin/tclsh$(TCL_VERSION_MAJOR)"

# tcllib is a pure Tcl library with no compilation step. Upstream 2.0 set
# "all: install" in its Makefile, which tries to install to host /usr during
# the build stage when DESTDIR is empty. Override BUILD_CMDS to do nothing.
define TCLLIB_BUILD_CMDS
	true
endef

$(eval $(autotools-package))
