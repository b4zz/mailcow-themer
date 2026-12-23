<img src="app/static/icon.svg" alt="" width="96">

# mailcow-themer

**New looks for [mailcow](https://mailcow.email), chosen by you, by the calendar, or at random.**

Themer gives mailcow 16 themes and 49 animated sign-in backgrounds, and a page where administrators decide what is shown when: snow in winter,
fireworks at New Year, something new every morning, or one look that suits your company all year.

![The Themer page: what mailcow shows now, and in the next two weeks](docs/images/now.webp)

## What it does

| | |
|---|---|
| **Themes** | 16, each in light and dark. Ten can be combined with animated sign-in backgrounds, which makes 278 looks in all |
| **Calendar** | Dates that come back every year, move with Easter, or happen once. Christmas, New Year, Easter, winter and summer are filled in |
| **Random** | A different theme from a group you put together: every hour, day or week, or for each visitor |
| **Preview** | See any look with your own logo before anybody else does |
| **Everything matches** | Webmail (SOGo) and your logo take the colours of the theme too, and so can other pages on the server |

[![The eight seasonal themes, in light and dark](docs/images/themes-seasonal.webp)](docs/themes.md)

**[See every theme and background](docs/themes.md)**

## How you use it

**1. Choose an everyday look.** One theme, a random one from a group, or mailcow's standard look.

**2. Let the calendar take over on special days.** When dates overlap, the shortest one counts, so Christmas goes before winter. The page shows what
comes in the next two weeks and in the year ahead.

[![The calendar, with Easter open for editing](docs/images/calendar.webp)](docs/using.md#calendar)

**3. Untick the backgrounds you do not like.** Random choices leave them out.

[![A preview of the theme Fold](docs/images/preview.webp)](docs/using.md#preview)

**[Read about every part of the page](docs/using.md)**

## Good to know

- **Only administrators can open it.** It uses mailcow's own sign-in, and it is not mentioned on any sign-in page.
- **Light for the browser.** A look is plain CSS, at most about 25 KB per stylesheet when compressed. No scripts, no videos, nothing from other
  servers. Animations stand still for people who asked their device for less motion.
- **Nothing runs in the background.** No container, timer, database or API key. Themer works out the look when a page is loaded.
- **mailcow's own files are not changed.** Themer uses the places mailcow keeps for add-ons, which updates leave alone. If something is wrong with
  Themer, mailcow shows its standard look.

## Quick start

You need mailcow-dockerized 2026-10 or newer, and root access and Python 3 on its host.

```sh
git clone https://github.com/b4zz/mailcow-themer.git /opt/mailcow-themer
cd /opt/mailcow-themer
./install.sh
```

mailcow's web pages are away for some seconds the first time. Mail is not affected.

Then open `https://<your mailcow hostname>/themer/`, signed in as an administrator. Nothing looks different until you choose something: the calendar is
off, and the everyday look is mailcow's own.

`./uninstall.sh` takes everything out of mailcow again. **[More about installing](docs/install.md)**

## Documentation

| | |
|---|---|
| [Using Themer](docs/using.md) | Every part of the page in depth, with pictures |
| [Themes and backgrounds](docs/themes.md) | All 16 themes and 49 backgrounds, and what goes with what |
| [Installing and maintaining](docs/install.md) | Requirements, updates, what changes in mailcow, troubleshooting |
| [How it works](docs/how-it-works.md) | How a look is chosen, webmail and logo, security, development |

The page itself always keeps its own neutral colours. Its pictures were taken with mailcow's standard look and logo.

## Licence

[MIT](LICENSE). The fonts Poppins and Roboto Slab have [their own licences](themes/fonts).
Not affiliated with mailcow or SOGo.
