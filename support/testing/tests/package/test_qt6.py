import os

import infra.basetest


class TestQt6(infra.basetest.BRTest):
    # The QML file runs with the qml tool of qt6declarative. It uses
    # the software renderer of Qt Quick and the offscreen platform, so
    # no OpenGL and no display are needed.
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        f"""
        BR2_PACKAGE_QT6=y
        BR2_PACKAGE_QT6BASE_GUI=y
        BR2_PACKAGE_QT6BASE_DEFAULT_QPA="offscreen"
        BR2_PACKAGE_QT6DECLARATIVE=y
        BR2_PACKAGE_QT6DECLARATIVE_QML_TOOL=y
        BR2_PACKAGE_QT6DECLARATIVE_QUICK=y
        BR2_PACKAGE_QT6POSITIONING=y
        BR2_PACKAGE_QT6QUICKTIMELINE=y
        BR2_PACKAGE_QT6SCXML=y
        BR2_PACKAGE_QT6SVG=y
        BR2_PACKAGE_QT6WEBSOCKETS=y
        BR2_ROOTFS_OVERLAY="{infra.filepath("tests/package/test_qt6/rootfs-overlay")}"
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

        self.assertRunOk("qml --version")

        cmd = "QT_QUICK_BACKEND=software qml /root/test_qt6.qml"
        output, exit_code = self.emulator.run(cmd, timeout=120)
        for check in ["js", "quick", "positioning", "timeline", "xmllistmodel",
                      "canvas", "svg", "websockets", "scxml"]:
            self.assertIn(f"qml: PASS {check}", output)
        self.assertEqual(exit_code, 0, output)
