import os

import infra.basetest


class TestRtla(infra.basetest.BRTest):
    # The rtla package enables the osnoise and timerlat tracers in the
    # kernel configuration.
    config = \
        """
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.2"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_LINUX_TOOLS_RTLA=y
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

        tracing = "/sys/kernel/tracing"
        self.assertRunOk(f"grep -q ' {tracing} tracefs ' /proc/mounts || "
                         f"mount -t tracefs nodev {tracing}")

        # Check that the kernel provides the tracers used by rtla.
        output, exit_code = self.emulator.run(f"cat {tracing}/available_tracers")
        self.assertEqual(exit_code, 0)
        tracers = " ".join(output).split()
        self.assertIn("osnoise", tracers)
        self.assertIn("timerlat", tracers)

        # Measure the operating system noise and the timer latency
        # for a few seconds, and print the summaries.
        output, exit_code = self.emulator.run("rtla osnoise top -q -d 5",
                                              timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertIn("Operating System Noise", "\n".join(output))

        output, exit_code = self.emulator.run("rtla timerlat top -q -d 5",
                                              timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertIn("Timer Latency", "\n".join(output))

        # Same through the symlink, with histograms.
        output, exit_code = self.emulator.run("timerlat hist -d 5",
                                              timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertRegex("\n".join(output), r"(?m)^count:\s+\d+")

        # rtla restores the tracing setup when it exits.
        output, exit_code = self.emulator.run(f"cat {tracing}/current_tracer")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["nop"])
