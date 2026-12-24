# Installing and maintaining

[Overview](../README.md) · [Using Themer](using.md) · [Themes and backgrounds](themes.md) · **Installing and maintaining** · [How it works](how-it-works.md)

- [Requirements](#requirements)
- [Install](#install)
- [Update](#update)
- [After a mailcow update](#after-a-mailcow-update)
- [Settings and backup](#settings-and-backup)
- [Stop or uninstall](#stop-or-uninstall)
- [What it changes in mailcow](#what-it-changes-in-mailcow)
- [When something is wrong](#when-something-is-wrong)

## Requirements

- mailcow-dockerized 2026-10 or newer, the first version with theme folders
- Python 3.9 or newer on the host, Docker with the compose plugin, and root access
- A folder for Themer whose path has no spaces or special characters

Webmail is optional. If SOGo is switched off in `mailcow.conf` (`SKIP_SOGO=y`), that part is left out.

## Install

```sh
git clone https://github.com/b4zz/mailcow-themer.git /opt/mailcow-themer
cd /opt/mailcow-themer
./install.sh
```

If mailcow is not in `/opt/mailcow-dockerized`, give its folder: `./install.sh /path/to/mailcow-dockerized`. Themer remembers it.

The first time, mailcow's web pages are away for some seconds, because its PHP container is made again with two extra folders. Mail is not affected.

Then open `/themer/` on your mailcow, signed in as an administrator. Nothing looks different until you choose something there. If a theme is chosen in
mailcow's own list, [that one goes first](using.md#when-mailcows-own-list-decides).

`install.sh` can be run again at any time. It changes only what is not already right, checks new settings for nginx, PHP and Docker Compose before they
are used, and puts the old ones back if they are not accepted.

## Update

```sh
cd /opt/mailcow-themer
git pull
./install.sh
```

Your settings stay. The web pages are away for some seconds only if a PHP file changed, since mailcow does not notice such changes by itself.

## After a mailcow update

There is usually nothing to do, because mailcow's updates leave Themer's files alone.

If the update brings a **new version of SOGo**, run `./install.sh` again. The colours for webmail are made from the stylesheets of the SOGo that is
installed, so until then new parts of it may show their original colours.

## Settings and backup

Everything you choose on the page is in one file, `data/config.json`. To move Themer to another server, copy that file after installing there, and give it
to the same owner: `chown 82:82 data/config.json`.

Delete the file to start again with the settings of a new installation.

## Stop or uninstall

**For a while:** choose a theme in mailcow's own list, under System > Configuration > Options > Customize. Or, on the Themer page, set Everyday to
*mailcow's standard look* and switch the calendar off.

**For good:**

```sh
cd /opt/mailcow-themer
./uninstall.sh
```

This takes everything out of mailcow, which gets back its standard look or the one chosen in its own list. The web pages are away for some seconds. The
folder `/opt/mailcow-themer`, with your settings in `data/`, stays until you delete it.

## What it changes in mailcow

| Place in mailcow's folder | What for |
|---|---|
| `data/web/css/themes/themer/` | The looks: stylesheets and fonts |
| `data/web/inc/vars.local.inc.php` | A marked block: the default theme, and the entry in the Apps menu |
| `data/conf/nginx/site.themer.custom` | The page `/themer/`, the colours for other pages, the logo and webmail |
| `docker-compose.override.yml` | Two folders for the PHP container |

These are places mailcow keeps for your own additions. Entries from you or from other add-ons in the same files are kept. No file of mailcow or SOGo is
changed.

## When something is wrong

| What you see | What to do |
|---|---|
| Nothing changes after saving | Look at the top of the Themer page. If mailcow's own list decides, press **Let Themer decide**. If the calendar is on, a date may be going before your everyday look |
| Webmail or the logo still has the old colours | The browser kept the old file. Reload with Ctrl+Shift+R, or Cmd+Shift+R on a Mac |
| Parts of webmail have other colours | SOGo was probably updated: run `./install.sh` again |
| The logo keeps its own colours | Only an SVG can be recoloured, and only colours written as `#rrggbb` or `#rgb` in it |
| Themer is not in the Apps menu | Look on the dashboard. It is [left out on some pages](using.md#open-the-page), and never shown to others than administrators |
| "Only mailcow administrators can use Themer" | You are signed in as a domain admin or a user. Sign out, and sign in at `/admin` |
| "The themes are missing" or "The settings could not be saved" | Run `./install.sh` again |
| "This page is out of date" | You signed in again in the meantime. Reload the page |
| mailcow suddenly has its standard look | Themer steps aside when something is wrong. The reason is in the log: `docker compose logs php-fpm-mailcow \| grep themer`, in mailcow's folder |
| The animations stand still | The device asks for less motion. On an iPhone, that is Settings > Accessibility > Motion |
