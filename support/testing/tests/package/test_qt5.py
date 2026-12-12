import os

import infra.basetest


class TestQt5(infra.basetest.BRTest):
    # The QML file runs with qmlscene from qt5declarative. It uses the
    # software renderer of Qt Quick and the offscreen platform, so no
    # OpenGL and no display are needed.
    rootfs_overlay = \
        infra.filepath("tests/package/test_qt5/rootfs-overlay")
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        f"""
        BR2_PACKAGE_QT5=y
        BR2_PACKAGE_QT5BASE_GUI=y
        BR2_PACKAGE_QT5BASE_DEFAULT_QPA="offscreen"
        BR2_PACKAGE_QT5DECLARATIVE=y
        BR2_PACKAGE_QT5DECLARATIVE_QUICK=y
        BR2_ROOTFS_OVERLAY="{rootfs_overlay}"
        BR2_TARGET_ROOTFS_EXT2=y
        BR2_TARGET_ROOTFS_EXT2_4=y
        BR2_TARGET_ROOTFS_EXT2_SIZE="256M"
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        ext2_file = os.path.join(self.builddir, "images", "rootfs.ext2")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-drive", f"file={ext2_file},if=scsi,format=raw"],
                           kernel_cmdline=["rootwait", "root=/dev/sda"])
        self.emulator.login()

        cmd = "QT_QUICK_BACKEND=software qmlscene /root/test_qt5.qml 2>&1"
        output, exit_code = self.emulator.run(cmd, timeout=120)
        for check in ["js", "json", "quick", "timer"]:
            self.assertIn(f"qml: PASS {check}", output)
        self.assertEqual(exit_code, 0, output)
