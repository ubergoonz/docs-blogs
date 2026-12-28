---
icon: simple/ubuntu
status: new
tags:
    - ubuntu
    - linux
    - mac-mini
---

# :simple-ubuntu: How to install Ubuntu on an Intel-based Mac Mini

## Introduction

Got an old Intel based mac lying around and could not get anymore latest macOS updates? Install Ubuntu to give it a new lease on life.

This guide walks you through creating a bootable Ubuntu USB installer and installing Ubuntu on your Intel-based Mac Mini.

I have tested this installing [Ubuntu 26.04.1 LTS](https://ubuntu.com/download/desktop){:target="_blank"} on an [Intel-based Mac Mini Late 2014](https://support.apple.com/en-sg/111931){:target="_blank"}.

## Prerequisites

| Component | Purpose |
| --- :| --- |
| A working computer with internet access | Download the Ubuntu ISO and create the bootable USB installer. |
| A USB flash drive with at least 8 GB of storage | Create the bootable USB installer. All data on the drive will be erased. |
| An Intel-based Mac Mini | Install Ubuntu. |
| Ethernet cable | Provide a wired internet connection during installation.[^1] |
| USB Cable | USB tethering from a smartphone to provide an internet connection during installation.[^2] |

## Step 1: Create a bootable Ubuntu USB installer

!!! info "This is is done on a macOS working computer, the mac mini that I am targeting to install Ubuntu"

### Download the Ubuntu ISO

Download the Ubuntu ISO from the [Ubuntu Desktop download page](https://ubuntu.com/download/desktop){:target="_blank"}.

### Create the USB installer from Terminal

!!! tip
    
    If you prompt an AI for a guide, it will likely recommend using a USB imaging tool such as [balenaEtcher](https://etcher.balena.io/){:target="_blank"} to flash the ISO to your USB drive. Select the Ubuntu ISO as the source and the USB drive as the destination, then start the flash. This will erase all data on the USB drive.
    Etcher can be flaky on macOS, so you can skip it and write the USB from Terminal.

!!! danger "This will erase all data on the selected USB drive. Make sure you back things up before proceeding."

    1. Insert the USB drive and open Terminal.
    2. Run `diskutil list` to identify the USB drive by its size and name. Double-check the disk number before proceeding; the next steps will erase the selected drive.
    3. Unmount the drive, replacing `N` with its disk number:

        ```bash
        diskutil unmountDisk /dev/diskN
        ```

    4. Write the ISO to the drive, replacing the paths and disk number with your own. Use the whole disk (`/dev/rdiskN`), not a partition such as `/dev/rdiskNs1`. This erases the drive.

        ```bash
        sudo dd if=/path/to/ubuntu.iso of=/dev/rdiskN bs=4m
        ```
        !!! info "`dd` can take several minutes and shows nothing while working. Press Ctrl+T to check progress."

    5. Wait for `dd` to finish, then eject the drive:

        ```bash
        diskutil eject /dev/diskN
        ```
## Step 2: Boot the Mac Mini from the USB installer

1. Insert the USB installer into the Mac Mini and reboot the Mac Mini.
2. Boot with **Option** (`⌥`) held down until the Startup Manager appears.
3. Select the USB installer from the Startup Manager and press **Return** (`↵`) to boot from it.
4. Continue with the installation process, following the on-screen prompts to install Ubuntu.

## Step 3: Post Installation

The installation will run for a while and once it is complete, restart the Mac Mini and remove the USB installer when prompted.

Once Ubuntu boots from the internal drive, complete the initial setup prompts to configure your user account and network connection.

Check on the other useful configuration guides

- [How to configure WiFi driver on intel-mac-mini](../configure/configure-wifi-driver-ubuntu-intel-mac-mini.md)
- [How to configure RDP on Ubuntu](../configure/configure-rdp-ubuntu.md)
- [How to connect to Ubuntu via RDP](../../../macos/how-to/rdp-ubuntu.md)

## Troubleshooting

[^1]: 
    **Ethernet Cable**
    A wired connection is recommended during installation to download updates and third-party drivers. 


[^2]: 
    **USB Cable**
    The Late 2014 Mac mini has a Broadcom Wi-Fi chip that needs an extra driver. If you do not have an Ethernet connection during installation, use USB tethering from a smartphone to provide internet access.



