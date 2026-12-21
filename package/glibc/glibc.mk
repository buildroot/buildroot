################################################################################
#
# glibc
#
################################################################################

# Generate version string using:
#   git describe --match 'glibc-*' --abbrev=40 origin/release/MAJOR.MINOR/master | cut -d '-' -f 2-
# When updating the version, please also update localedef
GLIBC_VERSION = 2.41-194-ge9c59a2443274c9745ec8fee847601ceba682b8d
GLIBC_SITE = https://gitlab.com/gnutools/glibc.git
GLIBC_SITE_METHOD = git

GLIBC_LICENSE = GPL-2.0+ (programs), LGPL-2.1+, BSD-3-Clause, MIT (library)
GLIBC_LICENSE_FILES = COPYING COPYING.LIB LICENSES
GLIBC_CPE_ID_VENDOR = gnu

# Extract the base version (e.g. 2.38) from GLIBC_VERSION in order to
# allow proper matching with the CPE database.
GLIBC_CPE_ID_VERSION = $(word 1, $(subst -,$(space),$(GLIBC_VERSION)))

# Fixed by glibc-2.41-57-g84bdbf8a6f2fdafd3661489dbb7f79835a52da82
GLIBC_IGNORE_CVES += CVE-2025-5745

# Fixed by glibc-2.41-60-g0c76c951620f9e12df2a89b2c684878b55bb6795
GLIBC_IGNORE_CVES += CVE-2025-5702

# Fixed by glibc-2.41-64-g1e16d0096d80a6e12d5bfa8e0aafdd13c47efd65
GLIBC_IGNORE_CVES += CVE-2025-8058

# Fixed by glibc-2.41-121-g1e2c1ea4307197ccece0cda574bcfebf9080894c
GLIBC_IGNORE_CVES += CVE-2026-0861

# Fixed by glibc-2.41-122-g15c9839a0b853f552b4ed9047841b6223f3c104d
GLIBC_IGNORE_CVES += CVE-2026-0915

# Fixed by glibc-2.41-123-gfb4db64a04ad6c96cd1fbb7e02eb59323b1f2ac2
GLIBC_IGNORE_CVES += CVE-2025-15281

# This CVE is considered as not being security issues by
# upstream glibc:
#  https://security-tracker.debian.org/tracker/CVE-2010-4756
GLIBC_IGNORE_CVES += CVE-2010-4756

# Fixed by glibc-2.41-121-g1e2c1ea4307197ccece0cda574bcfebf9080894c
GLIBC_IGNORE_CVES += CVE-2026-0861

# Fixed by glibc-2.41-122-g15c9839a0b853f552b4ed9047841b6223f3c104d
GLIBC_IGNORE_CVES += CVE-2026-0915

# Fixed by glibc-2.41-123-gfb4db64a04ad6c96cd1fbb7e02eb59323b1f2ac2
GLIBC_IGNORE_CVES += CVE-2025-15281

# Fixed by glibc-2.41-131-gdbd8335c8ce8af11226ee1514d7a020b15c63345
GLIBC_IGNORE_CVES += CVE-2026-4437

# Fixed by glibc-2.41-132-g502861645bb1baf650d58e2ddd6b230bc26676c9
GLIBC_IGNORE_CVES += CVE-2026-4438

# Fixed by glibc-2.41-135-g61737f43b1f0d9f64a6f16649625476b70f9f4d3
GLIBC_IGNORE_CVES += CVE-2026-4046

# Fixed by glibc-2.41-138-g8941538b92a574a24e9308e164869239d2b0d845
GLIBC_IGNORE_CVES += CVE-2026-5928

# Fixed by glibc-2.41-142-g1a74f82eedaf0987eda1f522121e6a48fac502e7
GLIBC_IGNORE_CVES += CVE-2026-5450

# Fixed by glibc-2.41-149-g0e8c56b386d72ba2ddf15784423f2e894c63a241
GLIBC_IGNORE_CVES += CVE-2026-5435

# Fixed by glibc-2.41-150-g05e1eaea619072a92ff1f5fefe1ac2dd5758829c
GLIBC_IGNORE_CVES += CVE-2026-6238

# Fixed by glibc-2.41-152-g965b580070b8184b0dd390800d9194291a600e67
GLIBC_IGNORE_CVES += CVE-2026-6791

# Fixed by glibc-2.41-153-gdfc8ef388ef7856f318ade7dec501f92ce54f9e3
GLIBC_IGNORE_CVES += CVE-2026-6368

# Fixed by glibc-2.41-156-g5256941bc811248670eda4636dccd0a390d34dec
GLIBC_IGNORE_CVES += CVE-2026-19499

# Fixed by glibc-2.41-157-ge43e46f94398b3de446fec11da1e7633ea5202ec
GLIBC_IGNORE_CVES += CVE-2026-77117

# Fixed by glibc-2.41-158-gec116a0fbedcc860631e525e70b409cf295f27da
GLIBC_IGNORE_CVES += CVE-2026-80489

# Fixed by 2.41-173-gbbdd55995f66a155ac043a49a8084e2414f96cde
GLIBC_IGNORE_CVES += CVE-2026-84243

# Fixed by 2.41-165-g629565b0c91dc326ac622b05982f21a374cd03c4
GLIBC_IGNORE_CVES += CVE-2026-86805

# Fixed by 2.41-166-gfa3ea0362354af7370abb5fe8c6f31a32a73af8e
GLIBC_IGNORE_CVES += CVE-2026-89092

# Fixed by 2.41-174-g92b93a3bc26c9f56e8347bc47ec047f9639fc6da
GLIBC_IGNORE_CVES += CVE-2026-100290

# Fixed by 2.41-175-g759bf2d1d3d2c3826f315dd88ee4a595d2aa9d88
GLIBC_IGNORE_CVES += CVE-2026-115819

# Fixed by 2.41-177-ge9a244233876ecaa18f6f7a63400965cad1123e8
GLIBC_IGNORE_CVES += CVE-2026-121758

# Fixed by glibc-2.41-180-g8ce0d03441c00092fb8388be62a9f0138d7ec86a
GLIBC_IGNORE_CVES += CVE-2026-126765

# Fixed by glibc-2.41-183-gcc68b2840b1db99ea520f8a59232d854eb4ba28e
GLIBC_IGNORE_CVES += CVE-2026-121757

# Fixed by glibc-2.41-186-gd9087f90b8422f76ce07aec025668fb15b3e519b
# and glibc-2.41-187-ge54d25883d80ecd66515fbbaeb6d64cf215d08eb
GLIBC_IGNORE_CVES += CVE-2026-136270

# Fixed by glibc-2.41-188-ge54d25883d80ecd66515fbbaeb6d64cf215d08eb
GLIBC_IGNORE_CVES += CVE-2026-145112

# Fixed by glibc-2.41-193-gb79b2b10f115556533021a9aa31e8bf9752e0d30
GLIBC_IGNORE_CVES += CVE-2026-148716

# Fixed by glibc-2.41-194-ge9c59a2443274c9745ec8fee847601ceba682b8d
GLIBC_IGNORE_CVES += CVE-2026-146837

# glibc is part of the toolchain so disable the toolchain dependency
GLIBC_ADD_TOOLCHAIN_DEPENDENCY = NO

# Before glibc is configured, we must have the first stage
# cross-compiler and the kernel headers
GLIBC_DEPENDENCIES = host-gcc-initial linux-headers host-bison host-gawk \
	$(BR2_MAKE_HOST_DEPENDENCY) $(BR2_PYTHON3_HOST_DEPENDENCY)

GLIBC_SUBDIR = build

GLIBC_INSTALL_STAGING = YES

# Thumb build is broken, build in ARM mode
ifeq ($(BR2_ARM_INSTRUCTIONS_THUMB),y)
GLIBC_EXTRA_CFLAGS += -marm
endif

# MIPS64 defaults to n32 so pass the correct -mabi if
# we are using a different ABI. OABI32 is also used
# in MIPS so we pass -mabi=32 in this case as well
# even though it's not strictly necessary.
ifeq ($(BR2_MIPS_NABI64),y)
GLIBC_EXTRA_CFLAGS += -mabi=64
else ifeq ($(BR2_MIPS_OABI32),y)
GLIBC_EXTRA_CFLAGS += -mabi=32
endif

ifeq ($(BR2_ENABLE_DEBUG),y)
GLIBC_EXTRA_CFLAGS += -g
endif

# glibc explicitly requires compile barriers between files
ifeq ($(BR2_TOOLCHAIN_GCC_AT_LEAST_4_7),y)
GLIBC_EXTRA_CFLAGS += -fno-lto
endif

# The stubs.h header is not installed by install-headers, but is
# needed for the gcc build. An empty stubs.h will work, as explained
# in http://gcc.gnu.org/ml/gcc/2002-01/msg00900.html. The same trick
# is used by Crosstool-NG.
ifeq ($(BR2_TOOLCHAIN_BUILDROOT_GLIBC),y)
define GLIBC_ADD_MISSING_STUB_H
	mkdir -p $(STAGING_DIR)/usr/include/gnu
	touch $(STAGING_DIR)/usr/include/gnu/stubs.h
endef
endif

GLIBC_CONF_ENV = \
	ac_cv_path_BASH_SHELL=/bin/$(if $(BR2_PACKAGE_BASH),bash,sh) \
	libc_cv_forced_unwind=yes \
	libc_cv_ssp=no

# POSIX shell does not support localization, so remove the corresponding
# syntax from ldd if bash is not selected.
ifeq ($(BR2_PACKAGE_BASH),)
define GLIBC_LDD_NO_BASH
	$(SED) 's/$$"/"/g' $(@D)/elf/ldd.bash.in
endef
GLIBC_POST_PATCH_HOOKS += GLIBC_LDD_NO_BASH
endif

# Override the default library locations of /lib64/<abi> and
# /usr/lib64/<abi>/ for RISC-V.
ifeq ($(BR2_riscv),y)
ifeq ($(BR2_RISCV_64),y)
GLIBC_CONF_ENV += libc_cv_slibdir=/lib64 libc_cv_rtlddir=/lib
else
GLIBC_CONF_ENV += libc_cv_slibdir=/lib32 libc_cv_rtlddir=/lib
endif
endif

# glibc requires make >= 4.0 since 2.28 release.
# https://www.sourceware.org/ml/libc-alpha/2018-08/msg00003.html
GLIBC_MAKE = $(BR2_MAKE)
GLIBC_CONF_ENV += ac_cv_prog_MAKE="$(BR2_MAKE)"

ifeq ($(BR2_PACKAGE_GLIBC_KERNEL_COMPAT),)
GLIBC_CONF_OPTS += --enable-kernel=$(call qstrip,$(BR2_TOOLCHAIN_HEADERS_AT_LEAST))
endif

# Even though we use the autotools-package infrastructure, we have to
# override the default configure commands for several reasons:
#
#  1. We have to build out-of-tree, but we can't use the same
#     'symbolic link to configure' used with the gcc packages.
#
#  2. We have to execute the configure script with bash and not sh.
#
# Glibc nowadays can be build with optimization flags f.e. -Os

GLIBC_CFLAGS = $(TARGET_OPTIMIZATION)

# glibc can't be built without optimization
ifeq ($(BR2_OPTIMIZE_0),y)
GLIBC_CFLAGS += -O1
endif

# glibc can't be built with Optimize for fast
ifeq ($(BR2_OPTIMIZE_FAST),y)
GLIBC_CFLAGS += -O2
endif

define GLIBC_CONFIGURE_CMDS
	mkdir -p $(@D)/build
	# Do the configuration
	(cd $(@D)/build; \
		$(TARGET_CONFIGURE_OPTS) \
		CFLAGS="$(GLIBC_CFLAGS) $(GLIBC_EXTRA_CFLAGS)" CPPFLAGS="" \
		CXXFLAGS="$(GLIBC_CFLAGS) $(GLIBC_EXTRA_CFLAGS)" \
		$(GLIBC_CONF_ENV) \
		$(SHELL) $(@D)/configure \
		--target=$(GNU_TARGET_NAME) \
		--host=$(GNU_TARGET_NAME) \
		--build=$(GNU_HOST_NAME) \
		--prefix=/usr \
		--enable-shared \
		$(if $(BR2_x86_64),--enable-lock-elision) \
		--with-pkgversion="Buildroot" \
		--disable-profile \
		--disable-werror \
		--without-gd \
		--with-headers=$(STAGING_DIR)/usr/include \
		$(if $(BR2_aarch64)$(BR2_aarch64_be),--enable-mathvec) \
		$(GLIBC_CONF_OPTS))
	$(GLIBC_ADD_MISSING_STUB_H)
endef

#
# We also override the install to target commands since we only want
# to install the libraries, and nothing more.
#

GLIBC_LIBS_LIB = \
	ld*.so.* libanl.so.* libc.so.* libdl.so.* libgcc_s.so.* \
	libm.so.* libpthread.so.* libresolv.so.* librt.so.* \
	libutil.so.* libnss_files.so.* libnss_dns.so.* libmvec.so.*

ifeq ($(BR2_PACKAGE_GDB),y)
GLIBC_LIBS_LIB += libthread_db.so.*
endif

ifeq ($(BR2_PACKAGE_GLIBC_UTILS),y)
GLIBC_TARGET_UTILS_USR_BIN = posix/getconf elf/ldd
GLIBC_TARGET_UTILS_SBIN = elf/ldconfig
ifeq ($(BR2_SYSTEM_ENABLE_NLS),y)
GLIBC_TARGET_UTILS_USR_BIN += locale/locale
endif
endif

define GLIBC_INSTALL_TARGET_CMDS
	for libpattern in $(GLIBC_LIBS_LIB); do \
		$(call copy_toolchain_lib_root,$$libpattern) ; \
	done
	$(foreach util,$(GLIBC_TARGET_UTILS_USR_BIN), \
		$(INSTALL) -D -m 0755 $(@D)/build/$(util) $(TARGET_DIR)/usr/bin/$(notdir $(util))
	)
	$(foreach util,$(GLIBC_TARGET_UTILS_SBIN), \
		$(INSTALL) -D -m 0755 $(@D)/build/$(util) $(TARGET_DIR)/sbin/$(notdir $(util))
	)
endef

$(eval $(autotools-package))
