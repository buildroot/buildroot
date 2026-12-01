################################################################################
#
# python-markdown-it-py
#
################################################################################

PYTHON_MARKDOWN_IT_PY_VERSION = 4.3.0
PYTHON_MARKDOWN_IT_PY_SOURCE = markdown_it_py-$(PYTHON_MARKDOWN_IT_PY_VERSION).tar.gz
PYTHON_MARKDOWN_IT_PY_SITE = https://files.pythonhosted.org/packages/16/fc/cee2c45553c9a9bf77d8b0c391560c556d7ed756b1f0bb35eb5d48db09ea
PYTHON_MARKDOWN_IT_PY_SETUP_TYPE = flit
PYTHON_MARKDOWN_IT_PY_LICENSE = MIT
PYTHON_MARKDOWN_IT_PY_LICENSE_FILES = LICENSE LICENSE.markdown-it
HOST_PYTHON_MARKDOWN_IT_PY_DEPENDENCIES = host-python-mdurl

$(eval $(python-package))
$(eval $(host-python-package))
