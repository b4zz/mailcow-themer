# Security

Themer changes how mailcow looks. It has no access to mail, and nothing in it needs a password.

## The parts

| | Runs as | Can reach |
|---|---|---|
| **The page** `/themer/` | mailcow's php-fpm | Its settings in `data/config.json`, and the theme setting in mailcow's own list. |
| **The look** (`themer.php`) | mailcow's php-fpm, on every page | Reads the settings. If something is wrong with them, mailcow keeps its standard look. |
| **`install.sh`, `uninstall.sh`** | root, when you start them | mailcow's folder. |

## The rules it enforces

- Only mailcow's administrators can open the page or save anything. mailcow's session and the account are checked on every request.
- Saving needs the token of the session, so other sites cannot do it.
- Settings are checked against lists of known themes, backgrounds, dates and time zones before they are saved.
- The logo is a file that somebody uploaded to mailcow. It is given out with rules that keep the browser from running anything in it.
- `data/` belongs to mailcow's PHP. The scripts that run as root therefore take nothing from there; what they remember is in `state/`, which only
  root can open.

## What you have to trust

- **mailcow's php-fpm.** Themer runs in it with the same rights as mailcow's own pages, and cannot protect mailcow from itself.

## Report a problem

Please report security problems privately, with "Report a vulnerability" on the repository's Security tab, not in a public issue.
