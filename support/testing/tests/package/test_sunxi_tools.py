from pathlib import Path
import subprocess

import infra.basetest


class TestHostSunxiTools(infra.basetest.BRHostPkgTest):
    hostpkgs = ["host-sunxi-tools"]
    config = infra.basetest.BRHostPkgTest.config + """
        BR2_PACKAGE_HOST_SUNXI_TOOLS=y
        """

    def test_run(self):
        bindir = Path(self.builddir) / "host/bin"
        board = Path(infra.filepath("tests/package/test_sunxi_tools/board.fex"))
        script = Path(self.builddir) / "script.bin"
        output = Path(self.builddir) / "board.fex"

        # bin2fex adds a blank line after the last section.
        subprocess.run([bindir / "fex2bin", board, script], check=True)
        subprocess.run([bindir / "bin2fex", script, output], check=True)
        self.assertEqual(output.read_text().rstrip(), board.read_text().rstrip())

        binary = subprocess.check_output([bindir / "sunxi-fexc", "-O", "bin"],
                                         input=board.read_bytes())
        self.assertEqual(binary, script.read_bytes())
        bad = subprocess.run([bindir / "fex2bin"], input=b"[target\n",
                             capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn(b"incomplete section", bad.stderr)

        # Each 16 KiB page is followed by 1280 bytes of out-of-band data.
        data = Path(self.builddir) / "data.bin"
        image = Path(self.builddir) / "nand.img"
        data.write_bytes(bytes(range(256)) * 256)
        cmd = [bindir / "sunxi-nand-image-builder", "-p", "16384",
               "-o", "1280", "-e", "0x400000", "-c"]
        subprocess.run(cmd + ["40/1024", data, image], check=True)
        self.assertEqual(image.stat().st_size, 4 * (16384 + 1280))

        # The controller does not support 20-bit ECC.
        bad = subprocess.run(cmd + ["20/1024", data, image], capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn(b"Invalid ECC strength", bad.stderr)
