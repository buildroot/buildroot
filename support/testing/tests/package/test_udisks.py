import os
import re

import infra.basetest


def strip_colors(text):
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


class TestUdisks(infra.basetest.BRTest):
    # udisks (and libblockdev, its backend) is tested on a loop device
    # set up by udisks itself. It needs udev, D-Bus and polkit, and a
    # kernel with loop block devices.
    kernel_fragment = \
        infra.filepath("tests/package/test_udisks/linux-udisks.fragment")
    config = \
        f"""
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_ROOTFS_DEVICE_CREATION_DYNAMIC_EUDEV=y
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.71"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="{kernel_fragment}"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_UDISKS=y
        BR2_TARGET_ROOTFS_CPIO=y
        BR2_TARGET_ROOTFS_CPIO_GZIP=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def udisksctl(self, args):
        cmd = f"udisksctl {args} --no-user-interaction"
        output, exit_code = self.emulator.run(cmd, timeout=60)
        self.assertEqual(exit_code, 0, output)
        return strip_colors("\n".join(output))

    def info(self, dev):
        self.assertRunOk("udevadm settle", timeout=60)
        output, exit_code = self.emulator.run(f"udisksctl info -b {dev}", timeout=60)
        self.assertEqual(exit_code, 0)
        return strip_colors("\n".join(output))

    def test_run(self):
        img = os.path.join(self.builddir, "images", "rootfs.cpio.gz")
        kern = os.path.join(self.builddir, "images", "Image")
        self.emulator.boot(arch="aarch64",
                           kernel=kern,
                           kernel_cmdline=["console=ttyAMA0"],
                           options=["-M", "virt", "-cpu", "cortex-a57",
                                    "-m", "512M", "-initrd", img])
        # Starting udev, D-Bus and polkit takes time under emulation.
        self.emulator.login(timeout=120)

        disk = "/tmp/disk.img"

        # Check daemons are running.
        self.assertRunOk("pidof dbus-daemon")
        self.assertRunOk("pidof polkitd")

        # udisksd is started by D-Bus activation.
        output, exit_code = self.emulator.run("udisksctl status", timeout=120)
        self.assertEqual(exit_code, 0)
        self.assertIn("MODEL", output[0])
        self.assertRunOk("pidof udisksd")

        # Set up a loop device on an ext4 image through udisks.
        self.assertRunOk(f"dd if=/dev/zero of={disk} bs=1M count=64")
        self.assertRunOk(f"mkfs.ext4 -q -L brdata {disk}", timeout=60)
        text = self.udisksctl(f"loop-setup -f {disk}")
        m = re.search(r"as (/dev/loop[0-9]+)", text)
        self.assertIsNotNone(m, text)
        loop = m.group(1)
        obj = "/org/freedesktop/UDisks2/block_devices/" + os.path.basename(loop)

        text = self.info(loop)
        self.assertRegex(text, rf"BackingFile:\s+{disk}")
        self.assertRegex(text, r"IdType:\s+ext4")
        self.assertRegex(text, r"IdLabel:\s+brdata")

        # Mount it, write a file, and unmount it.
        text = self.udisksctl(f"mount -b {loop}")
        m = re.search(r"Mounted \S+ at (\S+)", text)
        self.assertIsNotNone(m, text)
        mnt = m.group(1).rstrip(".")
        self.assertRunOk(f"grep -q ' {mnt} ext4 ' /proc/mounts")
        self.assertRunOk(f"echo udisks-ok > {mnt}/file.txt")
        self.udisksctl(f"unmount -b {loop}")
        self.assertRunNotOk(f"grep -q ' {mnt} ' /proc/mounts")

        # Format it again, with another label, through the D-Bus API:
        # this uses the filesystem plugin of libblockdev.
        cmd = "gdbus call --system --dest org.freedesktop.UDisks2 " + \
            f"--object-path {obj} --method org.freedesktop.UDisks2.Block.Format " + \
            "ext4 \"{'label': <'formatted'>}\""
        self.assertRunOk(cmd, timeout=120)
        text = self.info(loop)
        self.assertRegex(text, r"IdType:\s+ext4")
        self.assertRegex(text, r"IdLabel:\s+formatted")

        # The file is gone after formatting.
        text = self.udisksctl(f"mount -b {loop}")
        mnt = re.search(r"Mounted \S+ at (\S+)", text).group(1).rstrip(".")
        self.assertRunNotOk(f"[ -e {mnt}/file.txt ]")
        self.udisksctl(f"unmount -b {loop}")

        # Tear down the loop device.
        self.udisksctl(f"loop-delete -b {loop}")
        self.assertRunOk("udevadm settle", timeout=60)
        output, exit_code = self.emulator.run(f"cat /sys/block/{os.path.basename(loop)}/loop/backing_file")
        self.assertNotEqual(exit_code, 0)
