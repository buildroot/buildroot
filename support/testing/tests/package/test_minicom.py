import os

import infra.basetest


class TestMinicom(infra.basetest.BRTest):
    rootfs_overlay = \
        infra.filepath("tests/package/test_minicom/rootfs-overlay")
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        f"""
        BR2_PACKAGE_MINICOM=y
        BR2_ROOTFS_OVERLAY="{rootfs_overlay}"
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        self.assertRunOk("minicom --version")

        # runscript, the minicom scripting language interpreter, talks
        # to the "modem" on its standard input and output. Feed it the
        # expected answer and check that the script matches it.
        cmd = "echo pong | runscript /root/test.runscript 2>&1"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        text = "\n".join(output)
        self.assertIn("runscript started", text)
        self.assertIn("ping", text)
        self.assertIn("got pong", text)

        # Without the answer, the script must time out and fail.
        cmd = "sleep 15 | runscript /root/test.runscript 2>&1"
        output, exit_code = self.emulator.run(cmd, timeout=30)
        self.assertEqual(exit_code, 1)
        self.assertIn("no answer", "\n".join(output))
