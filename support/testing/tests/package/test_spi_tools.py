import os

import infra.basetest


class TestSpiTools(infra.basetest.BRTest):
    # The Qemu sabrelite machine emulates an i.MX6 with a SST25VF016B
    # SPI flash connected to the first ECSPI controller, which is
    # also described in the Kernel device tree. We rebind this device
    # to spidev to test the spi-tools against a real SPI slave. The
    # i.MX SPI driver needs the SDMA driver, which is built as a
    # module in imx_v6_v7_defconfig, so we build it in the Kernel.
    #
    # Note: this test enables host-qemu in order to have qemu
    # version >= 8.1.0 which includes the commit:
    # https://gitlab.com/qemu-project/qemu/-/commit/bd96e10071e4d44eea9b9c8888ed12d2f9d8fae9
    # which is needed to work with kernel >= 6.3 which includes the commit:
    # https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit/?id=496a4471b7c3ae5c0be1a3fccd69e7debc127e08
    # The Buildroot Docker image has a qemu 7.2.15. This host-qemu can
    # be removed when the Docker image will be updated.
    linux_fragment = \
        infra.filepath("tests/package/test_spi_tools/linux-spidev.fragment")
    config = \
        f"""
        BR2_arm=y
        BR2_cortex_a9=y
        BR2_ARM_ENABLE_VFP=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TOOLCHAIN_EXTERNAL_BOOTLIN=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttymxc0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.7"
        BR2_LINUX_KERNEL_DEFCONFIG="imx_v6_v7"
        BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="{linux_fragment}"
        BR2_LINUX_KERNEL_DTS_SUPPORT=y
        BR2_LINUX_KERNEL_INTREE_DTS_NAME="nxp/imx/imx6q-sabrelite"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_SPI_TOOLS=y
        BR2_TARGET_ROOTFS_CPIO=y
        BR2_TARGET_ROOTFS_CPIO_GZIP=y
        # BR2_TARGET_ROOTFS_TAR is not set
        BR2_PACKAGE_HOST_QEMU=y
        BR2_PACKAGE_HOST_QEMU_SYSTEM_MODE=y
        """

    spidev = "/dev/spidev0.0"

    def test_run(self):
        img = os.path.join(self.builddir, "images", "rootfs.cpio.gz")
        kern = os.path.join(self.builddir, "images", "zImage")
        dtb = os.path.join(self.builddir, "images", "imx6q-sabrelite.dtb")
        # The emulator always uses "-serial stdio" first, which is
        # connected to the first UART (ttymxc0).
        self.emulator.boot(arch="armv7",
                           kernel=kern,
                           kernel_cmdline=["console=ttymxc0"],
                           options=["-M", "sabrelite", "-smp", "4", "-m", "1G",
                                    "-dtb", dtb, "-initrd", img,
                                    "-display", "none"])
        self.emulator.login()

        # Check the programs can execute.
        self.assertRunOk("spi-config --version")
        self.assertRunOk("spi-pipe --version")

        # At boot, the flash is bound to the spi-nor driver. Rebind
        # it to spidev.
        dev = "/sys/bus/spi/devices/spi0.0"
        self.assertRunOk(f"echo spi0.0 > {dev}/driver/unbind")
        self.assertRunOk(f"echo spidev > {dev}/driver_override")
        self.assertRunOk("echo spi0.0 > /sys/bus/spi/drivers/spidev/bind")
        self.assertRunOk(f"test -c {self.spidev}")

        # Query the current configuration.
        output, exit_code = self.emulator.run(f"spi-config -d {self.spidev} -q")
        self.assertEqual(exit_code, 0)
        self.assertIn("mode=0", output[0])

        # Change the SPI mode, and check it is applied.
        self.assertRunOk(f"spi-config -d {self.spidev} -m 3")
        output, exit_code = self.emulator.run(f"spi-config -d {self.spidev} -q")
        self.assertEqual(exit_code, 0)
        self.assertIn("mode=3", output[0])
        self.assertRunOk(f"spi-config -d {self.spidev} -m 0")

        # Querying and setting options at the same time is not
        # allowed.
        self.assertRunNotOk(f"spi-config -d {self.spidev} -q -m 0")

        # Send the JEDEC "Read Identification" command (0x9f) to the
        # flash, and check its answer. The SST25VF016B has the
        # manufacturer ID 0xbf, and the device ID 0x2541.
        cmd = "printf '\\237\\000\\000\\000'"
        cmd += f" | spi-pipe -d {self.spidev} -b 4 -n 1 > /tmp/jedec-id"
        self.assertRunOk(cmd)
        output, exit_code = self.emulator.run("od -An -tx1 /tmp/jedec-id")
        self.assertEqual(exit_code, 0)
        self.assertIn("bf 25 41", output[0])
