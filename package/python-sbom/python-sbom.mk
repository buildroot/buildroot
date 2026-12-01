################################################################################
#
# python-sbom
#
################################################################################

PYTHON_SBOM_VERSION = 0.5.0
PYTHON_SBOM_SOURCE = python_sbom-$(PYTHON_SBOM_VERSION).tar.gz
PYTHON_SBOM_SITE = https://files.pythonhosted.org/packages/eb/2a/c65b33d002f4cb910afbe3a9cae6fb12cdf348fe62fe48c2b746401b079f
PYTHON_SBOM_SETUP_TYPE = hatch
PYTHON_SBOM_LICENSE = MIT, Apache-2.0 (schemas)
PYTHON_SBOM_LICENSE_FILES = LICENSE src/python_sbom/_validate/schemas/LICENSE
HOST_PYTHON_SBOM_DEPENDENCIES = \
	host-python-hatch-fancy-pypi-readme \
	host-python-hatch-vcs \
	host-python-packageurl-python \
	host-python-packaging \
	host-python-zipremove

$(eval $(host-python-package))
