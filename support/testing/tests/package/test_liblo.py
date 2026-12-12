import os
import time

import infra.basetest


class TestLiblo(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_LIBLO=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        port = 7770
        log = "/tmp/oscdump.log"

        # Start an OSC server dumping the messages it receives, over
        # UDP (given a port, the default) and TCP (given a URL).
        for proto, server in [("udp", f"{port}"), ("tcp", f"osc.tcp://:{port}")]:
            self.assertRunOk(f"( oscdump -L {server} > {log} 2>&1 & )")

            time.sleep(1)

            url = f"osc.{proto}://127.0.0.1:{port}/"
            cmd = f"oscsend {url} /buildroot/test ifsT 42 3.5 hello"
            self.assertRunOk(cmd)

            time.sleep(1)

            output, exit_code = self.emulator.run(f"cat {log}")
            self.assertEqual(exit_code, 0)
            text = "\n".join(output)
            self.assertIn("/buildroot/test ifsT 42 3.5", text)
            self.assertIn("\"hello\"", text)
