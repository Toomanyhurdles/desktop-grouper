# Desktop Grouper

Small group windows for the Cinnamon desktop. Each group looks like an ordinary desktop icon. Hover over it and it opens to show the icons you've dragged into it, so you can sort your desktop shortcuts into categories.

Made for Linux Mint 22 (Cinnamon), with the Nemo desktop turned on. On a Wayland session it runs through XWayland (the X11 compatibility layer). Wayland support is new, so please report anything odd.

## Install

Download the latest `.deb` file from the [Releases page](https://github.com/Toomanyhurdles/desktop-grouper/releases/latest), double-click it and choose **Install Package**. Or, in a terminal:

    sudo apt install ./desktop-grouper_*_all.deb

Desktop Grouper starts by itself every time you log in. To start it straight after installing, without logging out, open the main menu and choose **Desktop Grouper**. That also asks you to name your first group.

## Using it

- **New group:** right-click an empty part of the desktop and choose **New Group Window**. Alternatively, open Desktop Grouper from the main menu.
- **Add icons:** drag icons from the desktop onto a group.
  - Icons from the desktop (or from another group) are **moved** into the group.
  - Things dragged from anywhere else, such as a file in your Documents folder or an app from the main menu, are added as **shortcuts**. The original stays where it is.
- **Open an item:** hover to open the group, then double-click an icon, as you would on the desktop.
- **Take icons out:** drag them back onto the desktop or into another group. You can also right-click them and choose **Move to Desktop** or **Move to Group**.
- **Move a group:** hover to open it, then drag its title bar.
- **Group options:** right-click a group for:
  - Rename
  - Change Icon (500 colourful icons in 29 categories come with the program, plus your system's icons, or pick your own image)
  - Colour
  - Lock Position
  - Snap to Grid
  - Open Group Folder
  - Delete Group
- **Delete a group:** its icons go back onto the desktop, so nothing is lost.

## Updates

Right-click any group to see which version you have and whether it's up to date. Desktop Grouper checks GitHub for a new version shortly after it starts, then every hour, and again when you open the menu if it hasn't checked in the last 15 minutes. When a new version is out, the menu shows **Update to version …**. Click it and enter your password, and Desktop Grouper downloads the update, checks the file isn't damaged, installs it and restarts. Your groups aren't affected.

The same menu has **Open GitHub Page**.

## Where things are kept

- Each group is a normal folder inside **Desktop Groups** in your Home folder. You can always find your files there with the Files app.
- Group names, positions, icons and colours are saved in `~/.config/desktop-grouper/groups.json`.
- If a photo's preview can't be made, or an update fails, the reason is written to `~/.cache/desktop-grouper/log.txt`.

## Uninstall

    sudo apt remove desktop-grouper

Uninstalling leaves your **Desktop Groups** folder and everything in it alone.

## Build the .deb yourself

    ./build-deb.sh

## Licence

Desktop Grouper is MIT licensed.

The 500 colourful group icons are from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, used under its open licence. A copy of that licence is installed at `/usr/share/doc/desktop-grouper/NOTO-EMOJI-LICENSE.txt`.
