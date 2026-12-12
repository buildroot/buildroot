import os
import time

import infra.basetest


class TestBind(infra.basetest.BRTest):
    # The overlay provides a configuration serving a zone on the
    # loopback interface, so that the init script starts named.
    rootfs_overlay = \
        infra.filepath("tests/package/test_bind/rootfs-overlay")
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        f"""
        BR2_PACKAGE_BIND=y
        BR2_PACKAGE_BIND_SERVER=y
        BR2_PACKAGE_BIND_TOOLS=y
        BR2_ROOTFS_OVERLAY="{rootfs_overlay}"
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def dig(self, args):
        output, exit_code = self.emulator.run(f"dig @127.0.0.1 +short {args}", timeout=30)
        self.assertEqual(exit_code, 0)
        return output

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        self.assertRunOk("named -V")

        self.assertRunOk("named-checkconf /etc/bind/named.conf")
        self.assertRunOk("named-checkzone example.test /etc/bind/db.example.test")

        # The init script generated the control key and started named
        # as the named user. Wait for it to answer.
        self.assertRunOk("test -s /etc/rndc.key")
        self.assertRunOk("pidof named")

        for attempt in range(30):
            time.sleep(3)
            cmd = "rndc status"
            out, ret = self.emulator.run(cmd)
            out_str = "\n".join(out)
            if ret == 0 and "server is up and running" in out_str:
                break
        else:
            self.fail("Timeout while waiting for named server to be ready.")

        # Query the records of the zone.
        tests = [
            ("www.example.test A", "192.0.2.10"),
            ("mail.example.test AAAA", "2001:db8::25"),
            ("example.test MX", "10 mail.example.test."),
            ("info.example.test TXT", "\"Buildroot\"")
        ]
        for query, expected_result in tests:
            self.assertEqual(self.dig(query), [expected_result])

        # We query a non-existent entry and expect a NXDOMAIN.
        cmd = "dig @127.0.0.1 nothere.example.test A"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        self.assertIn("status: NXDOMAIN", "\n".join(output))

        # The other client tools.
        cmd = "host www.example.test 127.0.0.1"
        output, exit_code = self.emulator.run(cmd, timeout=30)
        self.assertEqual(exit_code, 0)
        self.assertIn("www.example.test has address 192.0.2.10", "\n".join(output))

        cmd = "nslookup -type=AAAA mail.example.test 127.0.0.1"
        output, exit_code = self.emulator.run(cmd, timeout=30)
        self.assertEqual(exit_code, 0)
        self.assertIn("2001:db8::25", "\n".join(output))

        # Change the zone, reload it, and check the new record.
        self.assertRunOk("cp /etc/bind/db.example.test /tmp/db.orig")
        self.assertRunOk("sed -i 's/2026121201/2026121202/' /etc/bind/db.example.test")
        self.assertRunOk("echo 'new IN A 192.0.2.20' >> /etc/bind/db.example.test")
        self.assertRunOk("rndc reload example.test", timeout=30)

        for attempt in range(30):
            time.sleep(1)
            if self.dig("new.example.test A") == ["192.0.2.20"]:
                break
        else:
            self.fail("Timeout while waiting for new.example.test to be ready.")

        # Stop the server through the init script.
        self.assertRunOk("/etc/init.d/S81named stop", timeout=30)
        for attempt in range(10):
            time.sleep(3)
            _, exit_code = self.emulator.run("pidof named")
            if exit_code != 0:
                break
        else:
            self.fail("Timeout while waiting for named to shutdown.")
