################################################################################
#
# python-sse-starlette
#
################################################################################

PYTHON_SSE_STARLETTE_VERSION = 4.0.1
PYTHON_SSE_STARLETTE_SOURCE = sse_starlette-$(PYTHON_SSE_STARLETTE_VERSION).tar.gz
PYTHON_SSE_STARLETTE_SITE = https://files.pythonhosted.org/packages/e5/74/65d52700401033bd2a0f230f92d909c66e08057a8adbe910acf5ad77bce0
PYTHON_SSE_STARLETTE_SETUP_TYPE = setuptools
PYTHON_SSE_STARLETTE_LICENSE = BSD-3-Clause
PYTHON_SSE_STARLETTE_LICENSE_FILES = LICENSE

$(eval $(python-package))
