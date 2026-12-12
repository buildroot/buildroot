import os

import infra.basetest


class TestLibFuse3(infra.basetest.BRTest):
    # libfuse3 is tested through fuse-overlayfs, a FUSE filesystem
    # using it. The kernel configuration of the qemu aarch64-virt
    # board enables FUSE.
    config = \
        """
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.71"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_FUSE_OVERLAYFS=y
        BR2_PACKAGE_LIBFUSE3=y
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
                           options=["-M", "virt", "-cpu", "cortex-a57",
                                    "-m", "256M", "-initrd", img])
        self.emulator.login()

        d = "/tmp/ovl"
        merged = f"{d}/merged"

        # Check the program can run.
        self.assertRunOk("fusermount3 -V")

        # Create test files and directories
        self.assertRunOk(f"mkdir -p {d}/lower {d}/upper {d}/work {merged}")
        self.assertRunOk(f"echo lower-content > {d}/lower/file.txt")
        self.assertRunOk(f"echo to-delete > {d}/lower/gone.txt")

        # Mount an overlay of a lower and an upper directory.
        cmd = f"fuse-overlayfs -o lowerdir={d}/lower,upperdir={d}/upper,workdir={d}/work {merged}"
        self.assertRunOk(cmd)

        # Check we can see the mount.
        output, exit_code = self.emulator.run(f"grep ' {merged} ' /proc/mounts")
        self.assertEqual(exit_code, 0)
        self.assertIn("fuse", output[0])

        # Read through the filesystem.
        output, exit_code = self.emulator.run(f"cat {merged}/file.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["lower-content"])

        # New files go to the upper directory.
        self.assertRunOk(f"echo new-content > {merged}/new.txt")
        output, exit_code = self.emulator.run(f"cat {d}/upper/new.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["new-content"])

        # Modified files are copied up, the lower one is unchanged.
        self.assertRunOk(f"echo modified > {merged}/file.txt")
        cmd = f"cat {merged}/file.txt {d}/upper/file.txt {d}/lower/file.txt"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["modified", "modified", "lower-content"])

        # Deleted files disappear from the merged view only.
        self.assertRunOk(f"rm {merged}/gone.txt")
        self.assertRunNotOk(f"test -e {merged}/gone.txt")
        self.assertRunOk(f"test -e {d}/lower/gone.txt")

        cmd = f"ls -1 --color=never {merged}"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["file.txt", "new.txt"])

        # Unmount with fusermount3.
        self.assertRunOk(f"fusermount3 -u {merged}")
        self.assertRunNotOk(f"grep ' {merged} ' /proc/mounts")
        self.assertRunOk(f"test ! -e {merged}/new.txt")
