################################################################################
#
# python-uv-build
#
################################################################################

PYTHON_UV_BUILD_VERSION = 0.13.14
PYTHON_UV_BUILD_SOURCE_PYPI = uv_build-$(PYTHON_UV_BUILD_VERSION).tar.gz
PYTHON_UV_BUILD_SITE_PYPI = https://files.pythonhosted.org/packages/d4/62/26c9365a1af505620dcef94a6efd923a7fbb00f9e9af502d9cfb42f6d676
PYTHON_UV_BUILD_SITE = $(PYTHON_UV_BUILD_SITE_PYPI)/$(PYTHON_UV_BUILD_SOURCE_PYPI)?buildroot-path=filename
PYTHON_UV_BUILD_SETUP_TYPE = maturin
PYTHON_UV_BUILD_LICENSE = MIT or Apache-2.0
PYTHON_UV_BUILD_LICENSE_FILES = LICENSE-APACHE LICENSE-MIT
PYTHON_UV_BUILD_CARGO_MANIFEST_PATH = crates/uv-build/Cargo.toml

$(eval $(host-python-package))
