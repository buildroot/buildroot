import os

import infra.basetest


class TestNfsUtils(infra.basetest.BRTest):
    # Test the NFS stack (libtirpc, rpcbind and nfs-utils): the
    # target exports a directory with the in-kernel NFS server and
    # mounts it over the loopback interface. The kernel needs both
    # the NFS client and server.
    kernel_fragment = \
        infra.filepath("tests/package/test_nfs_utils/linux-nfs.fragment")
    rootfs_overlay = \
        infra.filepath("tests/package/test_nfs_utils/rootfs-overlay")
    config = \
        f"""
        BR2_aarch64=y
        BR2_TOOLCHAIN_EXTERNAL=y
        BR2_TARGET_GENERIC_GETTY_PORT="ttyAMA0"
        BR2_LINUX_KERNEL=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION=y
        BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.18.2"
        BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
        BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="board/qemu/aarch64-virt/linux.config"
        BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="{kernel_fragment}"
        BR2_LINUX_KERNEL_NEEDS_HOST_OPENSSL=y
        BR2_PACKAGE_NFS_UTILS=y
        BR2_ROOTFS_OVERLAY="{rootfs_overlay}"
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

        server = "127.0.0.1"
        export = "/srv/nfs"
        mnt = "/tmp/mnt"

        # The init scripts start rpcbind, then the NFS server.
        self.assertRunOk("pidof rpcbind")
        self.assertRunOk("pidof rpc.mountd")
        self.assertRunOk("pidof rpc.statd")

        # The NFS services are registered with rpcbind. Buildroot does
        # not install /etc/rpc, so check the RPC program numbers:
        # portmapper, status (statd), nfs and mountd.
        output, exit_code = self.emulator.run(f"rpcinfo -p {server}")
        self.assertEqual(exit_code, 0)
        programs = [line.split()[0] for line in output[1:]]
        for prog in ["100000", "100024", "100003", "100005"]:
            self.assertIn(prog, programs)

        # The directory from /etc/exports is exported.
        output, exit_code = self.emulator.run("exportfs -v")
        self.assertEqual(exit_code, 0)
        self.assertTrue(output[0].startswith(export))

        output, exit_code = self.emulator.run(f"showmount -e {server}")
        self.assertEqual(exit_code, 0)
        self.assertIn(export, "\n".join(output[1:]))

        # Mount it with the nfs-utils helper, then read and write
        # through NFS.
        self.assertRunOk(f"mkdir -p {mnt}")
        self.assertRunOk(f"mount.nfs {server}:{export} {mnt} -o vers=3", timeout=60)
        output, exit_code = self.emulator.run(f"grep ' {mnt} ' /proc/mounts")
        self.assertEqual(exit_code, 0)
        self.assertIn(" nfs ", output[0])

        output, exit_code = self.emulator.run(f"cat {mnt}/hello.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["hello from the NFS server"])

        self.assertRunOk(f"echo hello from the NFS client > {mnt}/client.txt")
        self.assertRunOk("sync")
        output, exit_code = self.emulator.run(f"cat {export}/client.txt")
        self.assertEqual(exit_code, 0)
        self.assertEqual(output, ["hello from the NFS client"])

        # The mount is known to mountd.
        output, exit_code = self.emulator.run(f"showmount --all {server}")
        self.assertEqual(exit_code, 0)
        self.assertIn(f"{server}:{export}", "\n".join(output))

        output, exit_code = self.emulator.run("nfsstat -s -3")
        self.assertEqual(exit_code, 0)

        self.assertRunOk(f"umount {mnt}")
        self.assertRunNotOk(f"grep ' {mnt} ' /proc/mounts")

        # Unexporting the directory makes mounts fail.
        self.assertRunOk(f"exportfs -u {server}:{export}")
        self.assertRunNotOk(f"mount.nfs {server}:{export} {mnt} -o vers=3,retry=0", timeout=60)
