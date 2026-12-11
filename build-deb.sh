#!/bin/sh
# Builds desktop-grouper_<version>_all.deb in this folder.
set -e
cd "$(dirname "$0")"
VERSION=$(sed -n "s/^VERSION = '\(.*\)'/\1/p" src/desktop-grouper)
PKG=build/desktop-grouper
rm -rf build
install -Dm755 src/desktop-grouper                 $PKG/usr/bin/desktop-grouper
install -Dm644 data/desktop-grouper.desktop          $PKG/usr/share/applications/desktop-grouper.desktop
install -Dm644 data/desktop-grouper-autostart.desktop $PKG/etc/xdg/autostart/desktop-grouper.desktop
install -Dm644 data/desktop-grouper-new.nemo_action  $PKG/usr/share/nemo/actions/desktop-grouper-new.nemo_action
install -Dm644 data/desktop-grouper.svg              $PKG/usr/share/icons/hicolor/scalable/apps/desktop-grouper.svg
mkdir -p $PKG/usr/share/desktop-grouper/icons
install -m644 data/icons/*.svg data/icons/categories.txt $PKG/usr/share/desktop-grouper/icons/
install -Dm644 data/icons/NOTO-EMOJI-LICENSE.txt     $PKG/usr/share/doc/desktop-grouper/NOTO-EMOJI-LICENSE.txt
install -Dm644 LICENSE                               $PKG/usr/share/doc/desktop-grouper/copyright
install -Dm644 README.md                             $PKG/usr/share/doc/desktop-grouper/README.md
mkdir -p $PKG/DEBIAN
cat > $PKG/DEBIAN/control <<CTRL
Package: desktop-grouper
Version: $VERSION
Section: utils
Priority: optional
Architecture: all
Depends: python3 (>= 3.8), python3-gi, python3-gi-cairo, gir1.2-gtk-3.0
Recommends: nemo, gir1.2-cinnamondesktop-3.0, librsvg2-common
Maintainer: Toomanyhurdles <toomanyhurdles@users.noreply.github.com>
Description: Group desktop icons into small windows that open on hover
 Desktop Grouper adds small group windows to the Cinnamon desktop. Each
 one looks like a normal desktop icon until you hover over it, then opens
 to show the icons you've dragged into it. Create new groups by
 right-clicking an empty part of the desktop.
CTRL
cat > $PKG/DEBIAN/postinst <<'POST'
#!/bin/sh
set -e
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -q -t /usr/share/icons/hicolor || true
fi
POST
chmod 755 $PKG/DEBIAN/postinst
dpkg-deb --root-owner-group --build $PKG "desktop-grouper_${VERSION}_all.deb"
