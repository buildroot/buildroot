import os

import infra.basetest


class TestDash(infra.basetest.BRTest):
    rootfs_overlay = \
        infra.filepath("tests/package/test_dash/rootfs-overlay")
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        f"""
        BR2_PACKAGE_BUSYBOX_SHOW_OTHERS=y
        BR2_PACKAGE_DASH=y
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

        # The dash package registers itself as a login shell.
        self.assertRunOk("grep -qx /bin/dash /etc/shells")

        # Arithmetic expansion.
        output, exit_code = self.emulator.run("dash -c 'echo $((6 * 7))'")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["42"])

        # The exit status of the last command is returned.
        _, exit_code = self.emulator.run("dash -c 'exit 3'")
        self.assertEqual(exit_code, 3)

        # "set -e" stops the script at the first failing command.
        output, exit_code = self.emulator.run(
            "dash -c 'set -e; false; echo not-reached'")
        self.assertNotEqual(exit_code, 0)
        self.assertNotIn("not-reached", output)

        # Run a script using functions, loops, case, parameter
        # expansion, here-documents and command substitution.
        output, exit_code = self.emulator.run("dash /root/test.sh")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, [
            "sum=55",
            "file.tar",
            "gz",
            "number",
            "word",
            "line1 line2",
            "dash test OK",
        ])
