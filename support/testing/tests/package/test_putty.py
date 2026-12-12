import os

import infra.basetest


class TestPutty(infra.basetest.BRTest):
    # PuTTY is tested against a Dropbear SSH server running on the
    # target itself. pscp and psftp use the SFTP protocol, provided by
    # gesftpserver, that Dropbear runs as /usr/libexec/sftp-server.
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_DROPBEAR=y
        BR2_PACKAGE_GESFTPSERVER=y
        BR2_PACKAGE_PUTTY=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        key = "/root/id_ed25519.ppk"
        hostkey = "/tmp/hostkey"
        port = 2222

        for prog in ["plink", "pscp", "psftp", "puttygen"]:
            self.assertRunOk(f"{prog} -V")

        # Generate a client key without passphrase, and authorize its
        # public key for root.
        cmd = f"puttygen -q -t ed25519 --new-passphrase /dev/null -o {key}"
        self.assertRunOk(cmd, timeout=30)

        self.assertRunOk("mkdir -p -m 700 /root/.ssh")

        cmd = f"puttygen {key} -O public-openssh -o /root/.ssh/authorized_keys"
        self.assertRunOk(cmd)

        self.assertRunOk("grep -q '^ssh-ed25519 ' /root/.ssh/authorized_keys")

        output, exit_code = self.emulator.run(f"puttygen {key} -l")
        self.assertEqual(exit_code, 0)
        self.assertIn("ssh-ed25519 255 SHA256:", output[0])

        # Start a dedicated server with a single, known host key, so
        # that its fingerprint can be given to the PuTTY tools.
        self.assertRunOk(f"dropbearkey -t ed25519 -f {hostkey}", timeout=30)

        cmd = f"dropbearkey -y -f {hostkey} | sed -n 's/^Fingerprint: //p'"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        fingerprint = output[0].split()[-1]
        self.assertTrue(fingerprint.startswith("SHA256:"))

        self.assertRunOk(f"dropbear -r {hostkey} -p {port}")

        opts = f"-batch -P {port} -i {key} -hostkey {fingerprint}"

        # Run a remote command.
        cmd = f"plink -ssh {opts} root@127.0.0.1 'echo plink-ok'"
        output, exit_code = self.emulator.run(cmd, timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output[-1], "plink-ok")

        # Copy a file to the server and back.
        self.assertRunOk("echo pscp-ok > /tmp/src.txt")

        cmd = f"pscp -q {opts} /tmp/src.txt root@127.0.0.1:/tmp/dst.txt"
        self.assertRunOk(cmd, timeout=60)

        self.assertRunOk("cmp /tmp/src.txt /tmp/dst.txt")

        cmd = f"pscp -q {opts} root@127.0.0.1:/tmp/dst.txt /tmp/back.txt"
        self.assertRunOk(cmd, timeout=60)

        self.assertRunOk("cmp /tmp/src.txt /tmp/back.txt")

        # List a directory with psftp.
        self.assertRunOk("printf 'cd /tmp\\nls\\nquit\\n' > /tmp/psftp.cmd")

        cmd = f"psftp {opts} -b /tmp/psftp.cmd root@127.0.0.1"
        output, exit_code = self.emulator.run(cmd, timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertIn("dst.txt", "\n".join(output))

        # A wrong host key must be refused in batch mode.
        bad = "SHA256:" + "A" * 43
        cmd = f"plink -ssh -batch -P {port} -i {key} -hostkey {bad} root@127.0.0.1 true"
        self.assertRunNotOk(cmd, timeout=60)
