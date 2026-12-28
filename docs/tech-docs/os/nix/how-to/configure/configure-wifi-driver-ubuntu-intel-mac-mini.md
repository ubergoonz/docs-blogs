---
icon: material/wifi-settings
tag:
    - configure
---

# :material-wifi-settings: :simple-ubuntu: How to configure WiFi driver on Ubuntu on Intel Mac Mini

The Late 2014 Mac mini has a Broadcom Wi-Fi chip that needs an extra driver when [Ubuntu 26.04.1 LTS](https://ubuntu.com/download/desktop){:target="_blank"} is   [installed](../install/install-ubuntu-on-intel-mac-mini.md).

## Get a temporary internet connection

Plug in an Ethernet cable. If you don't have one, connect your phone by USB and turn on USB tethering (Android) or Personal Hotspot (iPhone).

### On the iPhone

1. On the iPhone, go to Settings → Personal Hotspot and turn on Allow Others to Join. Mobile data needs to be on.
2. Connect the iPhone to the Mac mini with a USB cable.
3. Unlock the iPhone, tap Trust when asked, and enter your passcode.
4. On Ubuntu, a wired connection should appear within a few seconds. Check with:

```bash
ping -c 3 ubuntu.com
```

If nothing appears, unplug and reconnect with the iPhone unlocked and the Personal Hotspot screen open. Also try a different cable, since some only charge.

Once you're online, run the driver install commands. This uses your mobile data, though the download should be fairly small if you skip a full system upgrade for now.

## Install the driver

Open Terminal (Ctrl+Alt+T):

```bash
sudo apt update
sudo apt install bcmwl-kernel-source
sudo reboot
```

Check Wi-Fi in the top-right menu after the reboot, and connect to your network.

If it still doesn't work, try the alternative package:

```bash
sudo apt purge bcmwl-kernel-source
sudo apt update
sudo apt install broadcom-sta-dkms
sudo reboot
```