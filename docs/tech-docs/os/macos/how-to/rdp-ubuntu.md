---
icon: material/remote-desktop
tag:
    - configure
---

# :material-remote-desktop: How to configure RDP to Ubuntu

> this is tested on [Ubuntu 26.04.1 LTS](https://ubuntu.com/download/desktop){:target="_blank"}

On macOS, you can use Microsoft Remote Desktop to connect to an Ubuntu desktop over RDP after you [configure RDP on Ubuntu](../../nix/how-to/configure/configure-rdp-ubuntu.md).

## Prerequisites

- Enable **Remote Desktop** on Ubuntu and note the connection credentials. See [How to configure RDP on Ubuntu](../../nix/how-to/configure/configure-rdp-ubuntu.md).
- Find the Ubuntu machine's IP address or hostname and make sure it is reachable from your Mac.

## Install Microsoft Remote Desktop

Install **Microsoft Remote Desktop** from the Mac App Store and open it.

## Connect from macOS

1. Open **Microsoft Remote Desktop** on your Mac.
2. Add a new PC and enter the Ubuntu machine's IP address or hostname, appending the port number if needed (for example, `192.168.1.100:3390` for Desktop Sharing when both modes are enabled).
3. Connect to the PC and enter the username and password configured for Remote Desktop on Ubuntu.

## Troubleshooting

I encountered issue with **Remote Login** and have to modify Microsoft Remote Desktop configurations. Unfortunately, you cannot edit it directly. You will have to 

1. export the configuration as an .rdp file
1. open the .rdp file in a text editor and set `use redirection server name:i: 1` (from `0`)
1. save the changes and re-import the .rdp file into Microsoft Remote Desktop

!!! tip "What I have found helpful"

    > If Windows Remote Desktop App hits an RDSTLS security error against GNOME Remote Desktop, a single user on the [r/Ubuntu Reddit thread](https://www.reddit.com/r/Ubuntu/comments/1n8pq1e/rdp_to_ubuntu_from_the_windows_app_on_macos/) reported a workaround: export the saved connection as an .rdp file, set `use redirection server name:i: 1` (from `0`), remove the original entry, and re-import the file.

