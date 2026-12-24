# How it works

[Overview](../README.md) · [Using Themer](using.md) · [Themes and backgrounds](themes.md) · [Installing and maintaining](install.md) · **How it works**

- [How a look is chosen](#how-a-look-is-chosen)
- [Random, but fair](#random-but-fair)
- [What a look is](#what-a-look-is)
- [Webmail](#webmail)
- [Your logo](#your-logo)
- [Colours for other pages](#colours-for-other-pages)
- [Security](#security)
- [Files](#files)
- [Development](#development)

## How a look is chosen

mailcow has a documented setting for its default theme, `$UI_THEME` in `vars.local.inc.php`. Themer adds a few lines there that work out the value each
time a page is loaded.

```mermaid
flowchart TD
  P[A mailcow page is loaded] --> L{Theme chosen in<br>mailcow's own list?}
  L -- yes --> M[That theme]
  L -- no --> C{Calendar on, and<br>a date covers today?}
  C -- yes --> S[The shortest date decides]
  C -- no --> E[The everyday look decides]
  S --> W{What does it show?}
  E --> W
  W -- "standard look" --> N[mailcow's standard look]
  W -- "one theme" --> T[That theme and background]
  W -- "a group" --> R[Theme and background for this<br>hour, day, week or visitor]
```

That takes two small JSON files, the settings and the list of looks, and no database or network. So there is nothing to schedule: at midnight, the next
page load simply has another answer. If a file is missing or damaged, the answer is empty, and mailcow shows its standard look.

"Today" is the date in the time zone on the Themer page. Easter is calculated for the Western (Gregorian) calendar.

## Random, but fair

Themer numbers the days, hours or weeks, and uses that number to go through a shuffled list. The list is shuffled again for every round, in a way that
gives the same result each time it is worked out. That is why:

- everybody sees the same look at the same time, without Themer having to store what was chosen
- the page can show the coming two weeks exactly
- every theme has its turn before one comes back, and never twice in a row

With *For each visitor, every day*, the choice comes from the visitor's IP address, browser name and the date instead. It is worked out on the spot, and
nothing about the visitor is stored. Somebody whose address changes during the day may get another look.

## What a look is

A look is a normal mailcow theme: a folder with `theme.css` and, for dark mode, `dark.css`. There is one folder for each combination of theme and
background, such as `fold-silk`. All of them are inside `css/themes/themer/`, so mailcow's own list is not filled with 278 entries.

The backgrounds are CSS with small vector drawings in it. Movement is mostly position, size and transparency, which browsers can usually leave to the graphics
chip. Each stylesheet is 3 to 25 KB when compressed, and a look needs one for light and one more for dark.

## Webmail

SOGo has a stylesheet of its own with all its colours. `install.sh` reads the one that is installed, picks out the rules that set a colour, and writes them
again with the colours of the theme. nginx then sends SOGo's file unchanged, with these rules after it.

A few lines are added in the same way to a script that every SOGo page loads. They pass on the light or dark choice from mailcow, and keep the cross that
closes a message at full size on phones, where SOGo squeezes it off the screen.

Without a theme the rules are left out, and webmail has its original colours.

## Your logo

`/themer/logo` reads the logo you uploaded to mailcow and gives it out in the colours of the theme:

- The main colour becomes the theme's, and other colours become as much lighter or darker as they were before, so shades and gradients stay.
- Greys become the theme's grey. Nearly black or nearly white text becomes whichever can be read.
- Black stays, because it is used for shadows.

The stored logo is only read. PNG and JPEG are passed on as they are, and without a logo of your own mailcow's cow stays as it is.

## Colours for other pages

`/themer/colours.css` has the colours of the theme that mailcow shows now, light and dark, as CSS variables. Any page on the same server can use it:

```html
<link rel="stylesheet" href="/themer/colours.css">
<style>
  body   { background: var(--theme-bg, #f5f5f5); color: var(--theme-text, #222) }
  button { background: var(--theme-accent, #0055aa); color: var(--theme-on-accent, #fff) }
</style>
```

The second value is what you get with mailcow's standard look, when the file is empty. Dark follows the device, or `data-theme="dark"` or `"light"` on the
`<html>` element.

| Variables, each starting with `--theme-` | |
|---|---|
| `bg`, `surface`, `soft`, `picked`, `segment` | Backgrounds: page, card, softer card, chosen row, part of a switch |
| `text`, `muted`, `link` | Text |
| `accent`, `accent-ink`, `on-accent`, `mark` | Buttons, coloured text, text on buttons, ticks |
| `bright`, `on-bright` | A colour that stands out on dark, and text on it |
| `line`, `field`, `track`, `shadow`, `radius` | Lines, borders of input fields, bars, shadows, corners |
| `good`, `warn`, `bad`, and each with `-soft` | States, and their backgrounds |
| `nav`, `nav-text`, `nav-muted`, `nav-hover`, `nav-line` | The top bar |
| `bar`, `bar-text` | A bar with a message |

[mailcow-insights](https://github.com/b4zz/mailcow-insights) and [mailcow-recover](https://github.com/b4zz/mailcow-recover) use it.

## Security

**Who gets in.** Every request for the page, even for its stylesheet, first goes through mailcow's own session check. The account also has to be an active
administrator in mailcow's database at that moment. Somebody who still has to finish two-factor sign-in or set a new password is not signed in yet. API
keys do not count.

**Changes** need the token of the session, and have to come from the page itself, not from another website.

**What is saved** is checked first: only themes, backgrounds, dates and names Themer knows how to handle are kept.

**What is public**, like the stylesheets of every website: the looks, `/themer/colours.css` and `/themer/logo`. The sign-in page shows all of them
anyway. They hold no settings, and nothing about your users.

**A logo is somebody's file**, so it is given out with rules that keep the browser from running anything in it.

Themer runs in mailcow's PHP container, with the same rights as mailcow's own pages. It can write only to its `data` folder there, and to one setting in
mailcow: *Let Themer decide* clears the theme in mailcow's own list.

## Files

| | |
|---|---|
| `app/themer.php` | Works out the look. The only part that runs on mailcow's own pages |
| `app/app.php`, `auth.php`, `clean.php`, `preview.php`, `static/` | The page: requests, sign-in check, checking settings, previews |
| `app/colours.php`, `logo.php`, `webmail.php` | Colours for other pages, the logo, and webmail |
| `app/defaults.json` | The settings of a new installation |
| `themes/tokens.py`, `base.css` | The colours, fonts and shapes of each theme, and the rules they share |
| `themes/scenes.py`, `more.py` | Backgrounds that several themes use |
| `themes/drift.py`, `cowhide.py`, `winter.py`, `newyear.py`, `summer.py` | Backgrounds that belong to one theme |
| `themes/build.py` | Puts it all together into the folders for mailcow |
| `themes/sogo.py`, `sogo-own.css` | The colours for webmail, and special cases |
| `mailcow/` | What `install.sh` puts into mailcow |
| `data/` | Your settings. Belongs to mailcow's PHP, so nothing in it is trusted by the scripts. Not in git |
| `state/` | For root only: where mailcow is, and copies of the files that were changed last. Not in git |

## Development

The page runs on your own computer with Docker, without a mail server. It needs a copy of mailcow's `data/web` folder for the stylesheets:

```sh
git clone --depth 1 https://github.com/mailcow/mailcow-dockerized.git
tests/demo.sh mailcow-dockerized/data/web          # http://localhost:8793/themer/
tests/demo.sh mailcow-dockerized/data/web test     # the checks
python3 tests/contrast.py                          # text that is hard to read
sh tests/scripts.sh                                # install.sh and uninstall.sh
python3 tests/test_override.py                     # other add-ons keep their lines in docker-compose.override.yml
```

GitHub runs the tests for every change on `main` and every pull request, together with Gitleaks (secrets), Semgrep (PHP, Python, JavaScript) and
Bandit (Python). CodeQL starts when the repository is public. All of it is in `.github/`.

In the demo everybody is an administrator. Run it with `ROLE=user` in front to see what others get.

**A new background** goes into `themes/more.py`, with its name, its kind and the themes it suits. It may only use the colours of the theme. Move only
the six layers all backgrounds share, so that it stands still for people who asked for less motion.

**A new theme** goes into `themes/tokens.py`, with colours for light and dark. Run `contrast.py` afterwards: text should be at least 4.5:1.
