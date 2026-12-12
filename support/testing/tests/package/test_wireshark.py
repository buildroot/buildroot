import os
import time

import infra.basetest


class TestWireshark(infra.basetest.BRTest):
    # Only the command line tools are built: tshark, dumpcap and the
    # capture file tools. The Qt GUI needs udev, so it is not enabled.
    # The root filesystem is too big for an initramfs in the memory of
    # the emulated machine, so it is an ext4 disk image.
    config = infra.basetest.BASIC_TOOLCHAIN_CONFIG + \
        """
        BR2_PACKAGE_WIRESHARK=y
        BR2_TARGET_ROOTFS_EXT2=y
        BR2_TARGET_ROOTFS_EXT2_4=y
        BR2_TARGET_ROOTFS_EXT2_SIZE="256M"
        # BR2_TARGET_ROOTFS_TAR is not set
        """

    def test_run(self):
        ext2_file = os.path.join(self.builddir, "images", "rootfs.ext2")
        self.emulator.boot(arch="armv5",
                           kernel="builtin",
                           options=["-drive", f"file={ext2_file},if=scsi,format=raw"],
                           kernel_cmdline=["rootwait", "root=/dev/sda"])
        self.emulator.login()

        cap = "/tmp/capture.pcapng"

        self.assertRunOk("tshark --version", timeout=60)

        # The loopback interface can be captured.
        output, exit_code = self.emulator.run("dumpcap -D", timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertIn("lo", "\n".join(output))

        # Capture some pings on the loopback interface.
        cmd = "( dumpcap"
        cmd += f" -q -i lo -f icmp -a packets:6 -w {cap}"
        cmd += " 2>/tmp/dumpcap.log & )"
        self.assertRunOk(cmd)

        for attempt in range(10):
            time.sleep(3)
            cmd = "grep -q Capturing /tmp/dumpcap.log"
            _, ret = self.emulator.run(cmd)
            if ret == 0:
                break
        else:
            self.fail("Timeout while waiting for dumpcap capture to start.")

        self.assertRunOk("ping -c 3 127.0.0.1")
        self.assertRunOk("wait", timeout=60)

        # Dissect the capture: 3 echo requests and 3 echo replies.
        cmd = f"tshark -r {cap} -Y 'icmp.type == 8' -T fields -e ip.dst 2>/dev/null | wc -l"
        output, exit_code = self.emulator.run(cmd, timeout=120)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["3"])

        cmd = f"tshark -r {cap} -Y 'icmp.type == 0' -T fields -e ip.src 2>/dev/null | sort -u"
        output, exit_code = self.emulator.run(cmd, timeout=120)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["127.0.0.1"])

        # The capture file tools.
        output, exit_code = self.emulator.run(f"capinfos -c {cap}", timeout=60)
        self.assertEqual(exit_code, 0)
        self.assertRegex("\n".join(output), r"Number of packets:\s+\d+")

        self.assertRunOk(f"editcap -F pcap {cap} /tmp/capture.pcap", timeout=60)
        cmd = "tshark -r /tmp/capture.pcap -Y icmp -T fields -e icmp.type 2>/dev/null | wc -l"
        output, exit_code = self.emulator.run(cmd, timeout=120)
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["6"])
