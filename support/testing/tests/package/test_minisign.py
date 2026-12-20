import os

import infra.basetest


class TestMinisign(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_MINISIGN=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        # Check the program can execute.
        self.assertRunOk("minisign -v")

        # We generate a test file to sign.
        fname = "file.txt"
        cmd = f"echo 'Hello Buildroot!' > {fname}"
        self.assertRunOk(cmd)

        # We generate an unencrypted key pair for the test.
        self.assertRunOk("minisign -G -W")

        # We sign our file with comments.
        trusted_comment = "A trusted comment."
        untrusted_comment = "An untrusted comment."
        cmd = [
            "minisign", "-S",
            f"-m '{fname}'",
            f"-t '{trusted_comment}'",
            f"-c '{untrusted_comment}'"
        ]
        self.assertRunOk(" ".join(cmd))

        # We check our comments are included in the signature file.
        out, ret = self.emulator.run(f"cat {fname}.minisig2")
        self.assertEqual(ret, 0)
        out_str = "\n".join(out)
        self.assertIn(trusted_comment, out_str)
        self.assertIn(untrusted_comment, out_str)

        # We verify the file signature.
        sig_chk_cmd = f"minisign -V -m {fname} -p minisign2.pub"
        self.assertRunOk(sig_chk_cmd)

        # We introduce some change in the original file.
        cmd = f"echo 'Some change.' >> {fname}"
        self.assertRunOk(cmd)

        # We verify the file signature again. We now expect a failure.
        self.assertRunNotOk(sig_chk_cmd)
