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


# gitlab-runner: 2xlarge
class TestPythonPy3MatplotlibQt6(TestPythonPackageBase):
    __test__ = True
    # Aarch64, to have more than 256 MB of memory. An ext4 root
    # filesystem on a virtio disk, not a cpio initrd: the image is big,
    # and this saves memory.
    config = \
        """
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.1.81"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_PACKAGE_QT6=y
        BR2_PACKAGE_QT6BASE_DEFAULT_QPA="offscreen"
        BR2_PACKAGE_PYTHON3=y
        BR2_PACKAGE_PYTHON_MATPLOTLIB=y
        BR2_PACKAGE_PYTHON_MATPLOTLIB_QT=y
        BR2_TARGET_ROOTFS_EXT2=y
        BR2_TARGET_ROOTFS_EXT2_4=y
        BR2_TARGET_ROOTFS_EXT2_SIZE="512M"
        # BR2_TARGET_ROOTFS_TAR is not set
        """
    sample_scripts = ["tests/package/sample_python_matplotlib_qt6.py"]
    # On the first run, matplotlib builds its font cache.
    timeout = 120

    def login(self):
        drive = os.path.join(self.builddir, "images", "rootfs.ext4")
        kern = os.path.join(self.builddir, "images", "Image")
        self.emulator.boot(arch="aarch64",
                           kernel=kern,
                           kernel_cmdline=["root=/dev/vda console=ttyAMA0"],
                           options=["-M", "virt", "-cpu", "cortex-a57", "-m", "512M",
                                    "-drive", f"file={drive},if=virtio,format=raw"])
        self.emulator.login()
