*******************
CZ.NIC Turris Omnia
*******************

This file documents the Buildroot support for the Turris Omnia, an
open-source router by CZ.NIC based on the Marvell Armada 385 SoC.

Vendor documentation:
https://docs.turris.cz/hw/omnia/omnia/

Bootloader
==========

This configuration does not build a bootloader. The board keeps U-Boot
and a rescue system in its SPI NOR flash, and a failed write there can
only be recovered over UART. The image relies on the U-Boot already
present on the board, which must support distro boot with
extlinux.conf. This was tested with U-Boot 2026.10 as built by Armbian.
The U-Boot shipped with current Turris OS has the same distro boot
commands in its default environment, but it was not tested.

Build
=====

  make cznic_turris_omnia_defconfig
  make

The result is output/images/disk.img.

Write the image
===============

The image is meant for a USB flash drive or an mSATA SSD. The internal
eMMC holds Turris OS, so do not write the image there unless you want
to replace it.

  dd if=output/images/disk.img of=/dev/<your-device> bs=1M conv=fdatasync

*** WARNING! The dd command will destroy all the device content. ***

The root filesystem is found by its partition UUID (4f4d4e49-01), so do
not attach two disks with this image at the same time.

Serial console
==============

The serial console is the only way to log in. It needs a 3.3 V UART
adapter on the serial header inside the case, at 115200 8N1. Log in as
root without a password.

Boot
====

U-Boot tries the internal eMMC first. To boot from a USB flash drive,
stop U-Boot on the serial console and run:

  => run bootcmd_usb0

For an mSATA SSD, run bootcmd_scsi0 instead. To boot from USB by
default, move usb0 to the front of boot_targets and save it. The
default list depends on the U-Boot version, so look at it first with
printenv boot_targets. With U-Boot 2026.10 the change is:

  => setenv boot_targets usb0 mmc0 nvme0 scsi0 pxe dhcp
  => saveenv

From a running Turris OS, the same change can be made with fw_setenv.

Network
=======

The WAN port is eth2 and gets its address over DHCP, a few seconds after
the login prompt appears.

The five LAN ports are lan0 to lan4 on the Marvell 88E6176 switch, with
eth0 and eth1 as its CPU ports. They are separate interfaces and stay
down after boot. To use them as one switch, put them into a bridge:

  ip link add br0 type bridge
  for port in lan0 lan1 lan2 lan3 lan4
  do
    ip link set $port master br0
    ip link set $port up
  done
  ip link set br0 up

Only the copper WAN port works. The SFP cage is not supported, because
it needs device tree changes that depend on the plugged module.
