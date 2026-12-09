from tests.package.test_python import TestPythonPackageBase


class TestPythonPy3Cramjam(TestPythonPackageBase):
    __test__ = True
    config = TestPythonPackageBase.config + \
        """
        BR2_PACKAGE_PYTHON3=y
        BR2_PACKAGE_PYTHON_CRAMJAM=y
        """
    sample_scripts = ["tests/package/sample_python_cramjam.py"]
