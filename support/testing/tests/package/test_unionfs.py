import os

import infra.basetest


class TestUnionFS(infra.basetest.BRTest):
    # We need to recompile a kernel with CONFIG_FUSE_FS, enabled by
    # libfuse3 kernel config fixup.
    config = \
        """
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.63"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_PACKAGE_UNIONFS=y
        BR2_TARGET_ROOTFS_CPIO=y
        BR2_TARGET_ROOTFS_CPIO_GZIP=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        img = os.path.join(self.builddir, "images", "rootfs.cpio.gz")
        kern = os.path.join(self.builddir, "images", "Image")
        self.emulator.boot(arch="aarch64",
                           kernel=kern,
                           kernel_cmdline=["console=ttyAMA0"],
                           options=["-M", "virt",
                                    "-cpu", "cortex-a57",
                                    "-m", "256M",
                                    "-initrd", img])
        self.emulator.login()

        # We check the program ran execute.
        self.assertRunOk("unionfs --version")

        # We create test directories.
        self.assertRunOk("mkdir -p dir1 dir2 merged")

        # We create empty test files.
        n_files = 10
        digits = list(map(str, range(n_files)))
        letters = list(map(chr, range(ord('a'), ord('a') + n_files)))
        path_digits = [f"dir1/{x}" for x in digits]
        path_letters = [f"dir2/{x}" for x in letters]
        files = " ".join(path_digits + path_letters)
        self.assertRunOk(f"touch {files}")

        # We setup our unionfs merged directory.
        self.assertRunOk("unionfs dir1=RO:dir2=RW merged")

        # We check we can list files in our merged directory.
        self.assertRunOk("ls -al merged")

        # We check the file list of the merged directory is the union
        # of our two directories.
        out, ret = self.emulator.run("( cd merged && echo * )")
        self.assertEqual(ret, 0)
        expected_list = " ".join(digits + letters)
        self.assertEqual(out[0], expected_list)

        # We mounted the 'dir1' directory as read-only. We should not
        # be able to write files named with digits.
        msg = "Hello Buildroot!"
        self.assertRunNotOk(f"echo '{msg}' > merged/1")

        # We mounted the 'dir2' directory as read-write. We should be
        # able to write files named with letters.
        self.assertRunOk(f"echo '{msg}' > merged/a")

        # We check the written message is observable from the original
        # 'dir2' directory.
        out, ret = self.emulator.run("cat dir2/a")
        self.assertEqual(ret, 0)
        self.assertEqual(out[0], msg)
