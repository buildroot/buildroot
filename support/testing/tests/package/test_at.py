import os
import time

import infra.basetest


class TestAt(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_AT=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def wait_for_file(self, path):
        # atd checks its queue every minute at most, but runs a job
        # scheduled "now" immediately when at signals it. Allow some
        # slack for slow emulation anyway.
        for attempt in range(30):
            time.sleep(3)
            cmd = f"test -f '{path}'"
            _, ret = self.emulator.run(cmd)
            if ret == 0:
                break
        else:
            self.fail(f"Timeout while waiting for file {path}.")

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        # The init script must have started the daemon.
        self.assertRunOk("pidof atd")

        # Run a job right away and check its result.
        self.assertRunOk("echo 'echo at-job-ok > /tmp/at.out' | at now")
        self.wait_for_file("/tmp/at.out")
        output, exit_code = self.emulator.run("cat /tmp/at.out")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["at-job-ok"])

        # The same with batch, which runs when the load allows it.
        self.assertRunOk("echo 'echo batch-job-ok > /tmp/batch.out' | batch")
        self.wait_for_file("/tmp/batch.out")
        output, exit_code = self.emulator.run("cat /tmp/batch.out")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["batch-job-ok"])

        # Queue a job in the future, list it, then remove it.
        self.assertRunOk("echo true | at now + 1 hour")
        output, exit_code = self.emulator.run("atq | wc -l")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["1"])

        self.assertRunOk("atrm $(atq | cut -f1)")
        output, exit_code = self.emulator.run("atq | wc -l")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["0"])
