import os
import time

import infra.basetest


class TestCups(infra.basetest.BRTest):
    # We use a specific configuration for:
    # - using Aarch64, to have more than 256MB memory,
    # - to have an ext4 rootfs image exposed as a virtio storage
    #   (rather than cpio initrd). This will save some memory, as the
    #   rootfs image is big.
    config = \
        """
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.63"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_PACKAGE_CUPS=y
        BR2_PACKAGE_CUPS_FILTERS=y
        BR2_PACKAGE_DEJAVU=y
        BR2_PACKAGE_GHOSTSCRIPT=y
        BR2_PACKAGE_POPPLER=y
        BR2_PACKAGE_POPPLER_UTILS=y
        BR2_PACKAGE_TESSERACT_OCR=y
        BR2_PACKAGE_TESSERACT_OCR_LANG_ENG=y
        BR2_TARGET_ROOTFS_EXT2=y
        BR2_TARGET_ROOTFS_EXT2_4=y
        BR2_TARGET_ROOTFS_EXT2_SIZE="256M"
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        drive = os.path.join(self.builddir, "images", "rootfs.ext4")
        kern = os.path.join(self.builddir, "images", "Image")
        self.emulator.boot(arch="aarch64",
                           kernel=kern,
                           kernel_cmdline=["root=/dev/vda console=ttyAMA0"],
                           options=["-M", "virt",
                                    "-cpu", "cortex-a57",
                                    "-m", "512M",
                                    "-smp", "2",
                                    "-drive", f"file={drive},if=virtio,format=raw"])
        self.emulator.login()

        printer_name = "TestPrinter"
        spool_dir = "/tmp/ippeveprinter-spool"
        msg = "Hello Buildroot!"

        self.assertRunOk(f"mkdir -p {spool_dir}")

        # We start the IPP printer emulator in background.
        printer_cmd = "ippeveprinter "
        printer_cmd += f"-v -p 8000 -k -d {spool_dir} "
        printer_cmd += "-f 'text/plain,application/pdf,image/pwg-raster,image/urf' "
        printer_cmd += printer_name
        cmd = f"( {printer_cmd} &> /var/log/ippeveprinter.log & )"
        self.assertRunOk(cmd)

        # We create the printer in cups.
        cmd = f"lpadmin -p {printer_name} -E -v ipp://127.0.0.1:8000/ipp/print -m everywhere"
        self.assertRunOk(cmd)

        # We set our new printer as the default.
        cmd = f"lpoptions -d {printer_name}"
        self.assertRunOk(cmd)

        # We list the printer options.
        cmd = "lpoptions -l"
        self.assertRunOk(cmd)

        # We show the cups queue status.
        cmd = "lpq"
        self.assertRunOk(cmd)

        # We check we should not have any completed job.
        cmd = "lpstat -W completed"
        out, ret = self.emulator.run(cmd)
        self.assertEqual(ret, 0)
        self.assertEqual(len(out), 0)

        # We print our test message.
        cmd = f"echo '{msg}' | lp"
        self.assertRunOk(cmd)

        # We wait until we see a completed print job.
        for attempt in range(30):
            time.sleep(3)

            cmd = "lpstat -W completed"
            out, ret = self.emulator.run(cmd)
            self.assertEqual(ret, 0)
            if len(out) > 0:
                break
        else:
            self.fail("Timeout while waiting for print job.")

        # We identify the most recent PDF file in our printer spool.
        cmd = f"ls -1t {spool_dir}/*.pdf | head -1"
        out, ret = self.emulator.run(cmd)
        self.assertEqual(ret, 0)
        pdf_file = out[0]

        # We rasterize the PDF file into a PPM image.
        cmd = f"pdftoppm {pdf_file} > out.ppm"
        self.assertRunOk(cmd)

        # We extract the text from our PPM image.
        cmd = "tesseract out.ppm out"
        self.assertRunOk(cmd)

        # We expect to see our initial message.
        cmd = "cat out.txt"
        out, ret = self.emulator.run(cmd)
        self.assertEqual(ret, 0)
        self.assertEqual(out[0], msg)
