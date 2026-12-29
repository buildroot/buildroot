import os

from tests.package.test_python import TestPythonPackageBase


# gitlab-runner: large
class TestPythonPy3Matplotlib(TestPythonPackageBase):
    __test__ = True
    config = \
        """
        BR2_arm=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TOOLCHAIN_EXTERNAL_BOOTLIN=y
        BR2_TOOLCHAIN_EXTERNAL_BOOTLIN_ARMV5_EABI_GLIBC_STABLE=y
        BR2_PACKAGE_PYTHON3=y
        BR2_PACKAGE_PYTHON_MATPLOTLIB=y
        BR2_TARGET_ROOTFS_EXT2=y
        BR2_TARGET_ROOTFS_EXT2_SIZE="250M"
        # BR2_TARGET_ROOTFS_TAR is not set
        """
    sample_scripts = ["tests/package/sample_python_matplotlib.py"]
    # On the first run, matplotlib builds its font cache.
    timeout = 120

    def login(self):
        ext2_file = os.path.join(self.builddir, "images", "rootfs.ext2")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-drive", f"file={ext2_file},if=scsi,format=raw"],
                           kernel_cmdline=["rootwait", "root=/dev/sda"])
        self.emulator.login()
