################################################################################
#
# python-annotated-doc
#
################################################################################

PYTHON_ANNOTATED_DOC_VERSION = 0.0.7
PYTHON_ANNOTATED_DOC_SOURCE = annotated_doc-$(PYTHON_ANNOTATED_DOC_VERSION).tar.gz
PYTHON_ANNOTATED_DOC_SITE = https://files.pythonhosted.org/packages/0b/7d/bdbf3062e5dae31da8b3de1e3269110beb93d268df4a7f6d22b167c6cee0
PYTHON_ANNOTATED_DOC_SETUP_TYPE = pep517
PYTHON_ANNOTATED_DOC_LICENSE = MIT
PYTHON_ANNOTATED_DOC_LICENSE_FILES = LICENSE
PYTHON_ANNOTATED_DOC_DEPENDENCIES = host-python-pdm-backend
HOST_PYTHON_ANNOTATED_DOC_DEPENDENCIES = host-python-pdm-backend

$(eval $(python-package))
$(eval $(host-python-package))
