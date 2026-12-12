import json
import os

import infra.basetest


class TestLibNvme(infra.basetest.BRTest):
    # libnvme is tested through nvme-cli, on an NVMe controller
    # emulated by qemu. json-c enables the JSON output of both.
    kernel_fragment = \
        infra.filepath("tests/package/test_libnvme/linux-nvme.fragment")
    config = \
        f"""
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.71"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="{kernel_fragment}"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_JSON_C=y
        BR2_PACKAGE_NVME=y
        BR2_TARGET_ROOTFS_CPIO=y
        BR2_TARGET_ROOTFS_CPIO_GZIP=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    serial = "BR2NVME0001"

    def test_run(self):
        img = os.path.join(self.builddir, "images", "rootfs.cpio.gz")
        kern = os.path.join(self.builddir, "images", "Image")
        nvme_img = os.path.join(self.builddir, "images", "nvme.img")
        with open(nvme_img, "wb") as f:
            f.truncate(64 * 1024 * 1024)
        self.emulator.boot(arch="aarch64",
                           kernel=kern,
                           kernel_cmdline=["console=ttyAMA0"],
                           options=["-M", "virt", "-cpu", "cortex-a57",
                                    "-m", "256M", "-initrd", img,
                                    "-drive", f"file={nvme_img},if=none,id=nvm,format=raw",
                                    "-device", f"nvme,serial={self.serial},drive=nvm"])
        self.emulator.login()

        self.assertRunOk("nvme version")

        self.assertRunOk("[ -c /dev/nvme0 ] && [ -b /dev/nvme0n1 ]")

        # List the controllers, in JSON format.
        output, exit_code = self.emulator.run("nvme list -o json", timeout=30)
        self.assertEqual(exit_code, 0)
        devices = json.loads("\n".join(output))["Devices"]
        self.assertEqual(len(devices), 1)
        self.assertEqual(devices[0]["SerialNumber"], self.serial)
        self.assertTrue(devices[0]["ModelNumber"].startswith("QEMU NVMe"))
        self.assertEqual(devices[0]["PhysicalSize"], 64 * 1024 * 1024)

        # Identify the controller and the namespace.
        output, exit_code = self.emulator.run("nvme id-ctrl /dev/nvme0", timeout=30)
        self.assertEqual(exit_code, 0)
        self.assertRegex("\n".join(output), rf"sn\s+:\s+{self.serial}")

        output, exit_code = self.emulator.run("nvme id-ns /dev/nvme0n1 -o json", timeout=30)
        self.assertEqual(exit_code, 0)
        ns = json.loads("\n".join(output))
        self.assertEqual(ns["nsze"], 64 * 1024 * 1024 // 512)

        output, exit_code = self.emulator.run("nvme smart-log /dev/nvme0", timeout=30)
        self.assertEqual(exit_code, 0)
        self.assertIn("critical_warning", "\n".join(output))

        # Write 8 blocks with an NVMe write command, read them back
        # with a read command, and through the block device.
        self.assertRunOk("dd if=/dev/urandom of=/tmp/in.bin bs=4096 count=1")

        cmd = "nvme write /dev/nvme0n1"
        cmd += " --start-block=16 --block-count=7 --data-size=4096"
        cmd += " --data=/tmp/in.bin"
        self.assertRunOk(cmd, timeout=30)

        cmd = "nvme read /dev/nvme0n1"
        cmd += " --start-block=16 --block-count=7 --data-size=4096"
        cmd += " --data=/tmp/out.bin"
        self.assertRunOk(cmd, timeout=30)

        self.assertRunOk("cmp /tmp/in.bin /tmp/out.bin")

        cmd = "dd if=/dev/nvme0n1 of=/tmp/blk.bin"
        cmd += " bs=512 skip=16 count=8 iflag=direct"
        self.assertRunOk(cmd)

        self.assertRunOk("cmp /tmp/in.bin /tmp/blk.bin")
