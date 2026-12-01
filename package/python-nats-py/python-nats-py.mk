################################################################################
#
# python-nats-py
#
################################################################################

PYTHON_NATS_PY_VERSION = 2.17.0
PYTHON_NATS_PY_SOURCE = nats_py-$(PYTHON_NATS_PY_VERSION).tar.gz
PYTHON_NATS_PY_SITE = https://files.pythonhosted.org/packages/ad/81/bb848a2b1a78e65be0a1127c6b3554fb3dffd9106111a21f7a466ef032a6
PYTHON_NATS_PY_SETUP_TYPE = pep517
PYTHON_NATS_PY_LICENSE = Apache-2.0
PYTHON_NATS_PY_LICENSE_FILES = LICENSE
PYTHON_NATS_PY_BUILD_OPTS = --skip-dependency-check
PYTHON_NATS_PY_DEPENDENCIES = host-python-uv-build

$(eval $(python-package))
