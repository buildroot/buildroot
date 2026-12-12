import os

import infra.basetest


class TestUtilLinux(infra.basetest.BRTest):
    # A kernel with loop block devices and the minix filesystem is
    # needed to partition, format and mount a disk image.
    kernel_fragment = \
        infra.filepath("tests/package/test_util_linux/linux-util-linux.fragment")
    config = \
        f"""
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.2"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="{kernel_fragment}"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_UTIL_LINUX=y
        BR2_PACKAGE_UTIL_LINUX_BINARIES=y
        BR2_PACKAGE_UTIL_LINUX_LOSETUP=y
        BR2_PACKAGE_UTIL_LINUX_MINIX=y
        BR2_PACKAGE_UTIL_LINUX_MOUNT=y
        BR2_PACKAGE_UTIL_LINUX_MOUNTPOINT=y
        BR2_PACKAGE_UTIL_LINUX_WIPEFS=y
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

        disk = "/tmp/disk.img"
        mnt = "/tmp/mnt"

        # The util-linux tools must be used, not the BusyBox applets.
        for prog in ["losetup", "mount", "lsblk", "sfdisk"]:
            output, exit_code = self.emulator.run(f"{prog} --version")
            self.assertEqual(exit_code, 0)
            self.assertIn("util-linux", output[0])

        output, exit_code = self.emulator.run("uuidgen")
        self.assertEqual(exit_code, 0)
        self.assertRegex(output[0],
                         r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")

        # Partition a disk image with a GPT: a Linux data partition
        # and a swap partition.
        self.assertRunOk(f"dd if=/dev/zero of={disk} bs=1M count=32")
        self.assertRunOk(f"printf 'label: gpt\\n,16M,L\\n,,S\\n' | sfdisk {disk}")

        output, exit_code = self.emulator.run(f"sfdisk --dump {disk}")
        self.assertEqual(exit_code, 0)
        self.assertIn("label: gpt", output)

        # Attach it to a loop device, scanning its partitions.
        output, exit_code = self.emulator.run(f"losetup --find --show --partscan {disk}")
        self.assertEqual(exit_code, 0)
        loop = output[0]
        self.assertRegex(loop, r"^/dev/loop[0-9]+$")

        part1 = f"{loop}p1"
        part2 = f"{loop}p2"
        name = os.path.basename(loop)
        output, exit_code = self.emulator.run(f"lsblk --list --noheadings --output NAME {loop}")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, [name, f"{name}p1", f"{name}p2"])

        # Create a swap area, then check its label with blkid and
        # enable it.
        self.assertRunOk(f"mkswap --label brswap {part2}")

        output, exit_code = self.emulator.run(f"blkid --match-tag TYPE --match-tag LABEL --output value {part2}")
        self.assertEqual(exit_code, 0)
        self.assertEqual(sorted(output), ["brswap", "swap"])

        self.assertRunOk(f"swapon {part2}")

        output, exit_code = self.emulator.run("swapon --show=NAME --noheadings")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, [part2])

        self.assertRunOk(f"swapoff {part2}")

        # Create, mount and check a minix filesystem.
        self.assertRunOk(f"mkfs.minix {part1}")

        output, exit_code = self.emulator.run(f"blkid --match-tag TYPE --output value {part1}")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["minix"])

        self.assertRunOk(f"mkdir -p {mnt}")
        self.assertRunNotOk(f"mountpoint -q {mnt}")
        self.assertRunOk(f"mount {part1} {mnt}")
        self.assertRunOk(f"mountpoint -q {mnt}")

        output, exit_code = self.emulator.run(f"findmnt --noheadings --output FSTYPE {mnt}")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["minix"])

        self.assertRunOk(f"echo util-linux-ok > {mnt}/file.txt")
        self.assertRunOk(f"umount {mnt}")
        self.assertRunOk(f"fsck.minix -f {part1}")

        # Mount it again, read-only, and read the file back.
        self.assertRunOk(f"mount -o ro {part1} {mnt}")

        output, exit_code = self.emulator.run(f"cat {mnt}/file.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["util-linux-ok"])

        self.assertRunOk(f"umount {mnt}")

        # Erase all signatures from the image and detach it.
        self.assertRunOk(f"wipefs --all {part1} {part2} {loop}")

        output, exit_code = self.emulator.run(f"blkid {part1}")
        self.assertNotEqual(exit_code, 0)

        self.assertRunOk(f"losetup --detach {loop}")

        output, exit_code = self.emulator.run("losetup --list --noheadings")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, [])
