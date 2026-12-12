import os

import infra.basetest


class TestLibNss(infra.basetest.BRTest):
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_LIBNSS=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        db = "sql:/root/nssdb"

        # Create a certificate database without password.
        self.assertRunOk("mkdir -p /root/nssdb")
        self.assertRunOk(f"certutil -N --empty-password -d {db}")

        # Generate a self-signed certificate with an EC key (fast
        # enough under emulation), using random data as key seed.
        self.assertRunOk("dd if=/dev/urandom of=/tmp/noise bs=64 count=1")
        cmd = f"certutil -S -d {db} -n brtest -s 'CN=Buildroot Test,O=Buildroot' " + \
            "-x -t 'P,,' -k ec -q nistp256 -v 12 -z /tmp/noise"
        self.assertRunOk(cmd, timeout=60)

        # The certificate and its private key are in the database.
        output, exit_code = self.emulator.run(f"certutil -L -d {db}")
        self.assertEqual(exit_code, 0)
        self.assertTrue(any(line.startswith("brtest") for line in output))

        output, exit_code = self.emulator.run(f"certutil -K -d {db}")
        self.assertEqual(exit_code, 0)
        self.assertIn("brtest", "\n".join(output))

        output, exit_code = self.emulator.run(f"certutil -L -d {db} -n brtest")
        self.assertEqual(exit_code, 0)
        self.assertIn("Subject: \"CN=Buildroot Test,O=Buildroot\"", "\n".join(output))

        # Verify it as a trusted SSL server certificate.
        output, exit_code = self.emulator.run(f"certutil -V -d {db} -n brtest -u V")
        self.assertEqual(exit_code, 0)
        self.assertIn("certificate is valid", "\n".join(output))

        # Export it in ASCII (PEM), delete it, and import it back.
        self.assertRunOk(f"certutil -L -d {db} -n brtest -a > /tmp/brtest.pem")
        self.assertRunOk("grep -q 'BEGIN CERTIFICATE' /tmp/brtest.pem")
        self.assertRunOk(f"certutil -D -d {db} -n brtest")
        self.assertRunNotOk(f"certutil -L -d {db} -n brtest")
        self.assertRunOk(f"certutil -A -d {db} -n brtest -t 'P,,' -a -i /tmp/brtest.pem")
        self.assertRunOk(f"certutil -L -d {db} -n brtest")
