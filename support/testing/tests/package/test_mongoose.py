import os

import infra.basetest


class TestMongoose(infra.basetest.BRTest):
    # Mongoose is a static library: it is tested through a small HTTP
    # server using it.
    br2_external = [infra.filepath("tests/package/br2-external/mongoose")]
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_MONGOOSE=y
        BR2_PACKAGE_MONGOOSE_TEST=y
        BR2_TARGET_ROOTFS_CPIO=y
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        cpio_file = os.path.join(self.builddir, "images", "rootfs.cpio")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-initrd", cpio_file])
        self.emulator.login()

        url = "http://127.0.0.1:8000"
        self.assertRunOk("mkdir -p /tmp/www")
        self.assertRunOk("echo 'Hello from Mongoose' > /tmp/www/index.html")
        self.assertRunOk(f"mongoose-test {url} /tmp/www &")
        # Wait for server to be ready
        self.assertRunOk(f"for i in $(seq 30); do wget -q -O /dev/null {url}/ "
                         "&& break; sleep 1; done")

        # Static file serving.
        output, exit_code = self.emulator.run(f"wget -q -O - {url}/index.html")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["Hello from Mongoose"])

        # Query string parsing.
        output, exit_code = self.emulator.run(f"wget -q -O - '{url}/api/sum?a=2&b=40'")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ['{"sum":42}'])

        # JSON request body parsing.
        cmd = f"wget -q -O - --header 'Content-Type: application/json' " \
            f"--post-data '{{\"a\":-8,\"b\":108}}' {url}/api/sum"
        output, exit_code = self.emulator.run(cmd)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ['{"sum":100}'])

        # Missing files return a 404 error.
        self.assertRunNotOk(f"wget -q -O - {url}/missing.html")

        self.assertRunOk("kill %1")
