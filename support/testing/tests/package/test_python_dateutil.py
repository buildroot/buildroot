from tests.package.test_python import TestPythonPackageBase


class TestPythonPy3Dateutil(TestPythonPackageBase):
    __test__ = True
    config = TestPythonPackageBase.config + \
        """
        BR2_PACKAGE_PYTHON3=y
        BR2_PACKAGE_PYTHON_DATEUTIL=y
        """
    sample_scripts = ["tests/package/sample_python_dateutil.py"]
    timeout = 15
