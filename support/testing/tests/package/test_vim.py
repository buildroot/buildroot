import os

import infra.basetest


class TestVim(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_BUSYBOX_SHOW_OTHERS=y
        BR2_PACKAGE_VIM=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        output, exit_code = self.emulator.run("vim --version")
        self.assertEqual(exit_code, 0)
        self.assertTrue(output[0].startswith("VIM - Vi IMproved"))

        # vi is a symlink to vim.
        output, exit_code = self.emulator.run("vi --version")
        self.assertEqual(exit_code, 0)
        self.assertTrue(output[0].startswith("VIM - Vi IMproved"))

        # Edit a file non-interactively in silent Ex mode: a
        # substitution, then a normal mode command deleting the
        # first line.
        self.assertRunOk("printf 'one foo\\ntwo foo\\nthree foo\\n' > /tmp/file.txt")
        cmd = "vim -Nes -u NONE -c '%s/foo/bar/g' -c 'normal! ggdd' -c 'wq' /tmp/file.txt"
        self.assertRunOk(cmd)
        output, exit_code = self.emulator.run("cat /tmp/file.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["two bar", "three bar"])

        # Vim script evaluation.
        cmd = "vim -Nes -u NONE -c 'call writefile([string(6 * 7)], \"/tmp/eval.txt\")' -c 'qa!'"
        self.assertRunOk(cmd)
        output, exit_code = self.emulator.run("cat /tmp/eval.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["42"])

        # The runtime files (installed by default) provide filetype
        # detection and syntax highlighting.
        self.assertRunOk("printf 'int main(void) { return 0; }\\n' > /tmp/hello.c")
        cmd = "vim -Nes -u NONE -c 'filetype on' -c 'syntax on' " + \
            "-c 'edit /tmp/hello.c' " + \
            "-c 'call writefile([&filetype, get(b:, \"current_syntax\", \"none\")], \"/tmp/syn.txt\")' " + \
            "-c 'qa!'"
        self.assertRunOk(cmd)
        output, exit_code = self.emulator.run("cat /tmp/syn.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["c", "c"])
