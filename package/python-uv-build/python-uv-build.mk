################################################################################
#
# python-uv-build
#
################################################################################

PYTHON_UV_BUILD_VERSION = 0.13.10
PYTHON_UV_BUILD_SOURCE_PYPI = uv_build-$(PYTHON_UV_BUILD_VERSION).tar.gz
PYTHON_UV_BUILD_SITE_PYPI = https://files.pythonhosted.org/packages/11/a6/4912aca84a5d778d2c5e24d5416ffab0d7ab51dd6b86b0cd8be7fc417de4
PYTHON_UV_BUILD_SITE = $(PYTHON_UV_BUILD_SITE_PYPI)/$(PYTHON_UV_BUILD_SOURCE_PYPI)?buildroot-path=filename
PYTHON_UV_BUILD_SETUP_TYPE = maturin
PYTHON_UV_BUILD_LICENSE = MIT or Apache-2.0
PYTHON_UV_BUILD_LICENSE_FILES = LICENSE-APACHE LICENSE-MIT
PYTHON_UV_BUILD_CARGO_MANIFEST_PATH = crates/uv-build/Cargo.toml

$(eval $(host-python-package))
