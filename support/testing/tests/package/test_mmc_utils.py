import os

import infra.basetest


class TestMmcUtils(infra.basetest.BRTest):
    # mmc-utils is tested on an SD card emulated by the MMC controller
    # of the qemu vexpress-a9 machine.
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_MMC_UTILS=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        sd_img = os.path.join(self.builddir, "images", "sd.img")
        with open(sd_img, "wb") as f:
            f.truncate(64 * 1024 * 1024)
        self.emulator.boot(arch="armv7",
                           kernel="builtin",
                           options=["-initrd", cpio_file,
                                    "-drive", f"file={sd_img},if=sd,format=raw"])
        self.emulator.login()

        self.assertRunOk("test -b /dev/mmcblk0")

        output, exit_code = self.emulator.run("echo /sys/class/mmc_host/mmc0/mmc0:*")
        self.assertEqual(exit_code, 0)
        card = output[0]
        output, exit_code = self.emulator.run(f"cat {card}/type")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["SD"])

        # Decode the card registers exported in sysfs.
        output, exit_code = self.emulator.run(f"mmc cid read {card}")
        self.assertEqual(exit_code, 0)
        text = "\n".join(output)
        self.assertIn("product: 'QEMU!'", text)
        self.assertIn("serial: 0xdeadbeef", text)

        output, exit_code = self.emulator.run(f"mmc csd read {card}")
        self.assertEqual(exit_code, 0)
        self.assertIn("capacity: 64.00Mbyte (67108864 bytes", "\n".join(output))

        output, exit_code = self.emulator.run(f"mmc scr read {card}")
        self.assertEqual(exit_code, 0)
        self.assertIn("bus widths:", "\n".join(output))

        # The commands sending requests to the card through the MMC
        # ioctl interface are not tested: they time out on the MMC
        # controller emulated by qemu.
