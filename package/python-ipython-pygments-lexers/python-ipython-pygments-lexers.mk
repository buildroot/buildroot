################################################################################
#
# python-ipython-pygments-lexers
#
################################################################################

PYTHON_IPYTHON_PYGMENTS_LEXERS_VERSION = 1.2.0
PYTHON_IPYTHON_PYGMENTS_LEXERS_SOURCE = ipython_pygments_lexers-$(PYTHON_IPYTHON_PYGMENTS_LEXERS_VERSION).tar.gz
PYTHON_IPYTHON_PYGMENTS_LEXERS_SITE = https://files.pythonhosted.org/packages/14/80/39a908d732c42694677cae5fa8d4023483f8b2fb4a0f62aec404a18be4fc
PYTHON_IPYTHON_PYGMENTS_LEXERS_SETUP_TYPE = flit
PYTHON_IPYTHON_PYGMENTS_LEXERS_LICENSE = BSD-3-Clause
PYTHON_IPYTHON_PYGMENTS_LEXERS_LICENSE_FILES = LICENSE

$(eval $(python-package))
