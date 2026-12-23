# Using Themer

[Overview](../README.md) · **Using Themer** · [Themes and backgrounds](themes.md) · [Installing and maintaining](install.md) · [How it works](how-it-works.md)

- [Open the page](#open-the-page)
- [Now: the everyday look](#now-the-everyday-look)
- [Calendar](#calendar)
- [Groups](#groups)
- [Themes and backgrounds you like](#themes-and-backgrounds-you-like)
- [Preview](#preview)
- [Saving](#saving)
- [When mailcow's own list decides](#when-mailcows-own-list-decides)
- [What your users see](#what-your-users-see)
- [Examples](#examples)

## Open the page

Sign in to mailcow as an administrator and choose **Themer** in the Apps menu, or open `/themer/`. Domain admins and mailbox users cannot open it.

The menu has Themer on the dashboard, the configuration, the mailbox and the queue page. It is missing on pages that administrators share with
others, such as the quarantine, because mailcow cannot show a menu entry to administrators only.

The page works on phones, and follows the light or dark choice you made in mailcow.

<p>
<img src="images/phone-dark.webp" alt="Themer on a phone, in dark" width="300">
<img src="images/phone-calendar.webp" alt="The calendar on a phone" width="300">
</p>

## Now: the everyday look

![What mailcow shows now, the everyday look, and the next two weeks](images/now.webp)

At the top is the sign-in page as it looks right now, and why: because it is your everyday look, because of a date in the calendar, or because a theme
is [chosen in mailcow's own list](#when-mailcows-own-list-decides).

**Everyday** is used on every day without a date in the calendar. Under **Show** you can choose:

| | |
|---|---|
| **mailcow's standard look** | As if Themer was not there |
| **Random from a group** | A different theme each time, see [Groups](#groups) |
| **One theme** | Always this one. For themes with several backgrounds you also choose the **sign-in background**: a fixed one, or *Any that I like* for a random one |

**Random choices change** sets how often random themes and backgrounds change, everyday and in the calendar:

| | |
|---|---|
| **Every day** | At midnight |
| **Every hour** | On the hour |
| **Every Monday** | At midnight between Sunday and Monday |
| **For each visitor, every day** | Two people can see different looks. One visitor keeps the same look for the whole day |

**Time zone** decides when midnight is. It starts as the one mailcow uses.

**The next two weeks** shows what comes each day. Click a day to preview it. When choices change every hour, it shows how things look at noon.

## Calendar

![The calendar, with Easter open for editing](images/calendar.webp)

**Follow the calendar** switches the whole calendar on or off. It is off after installing. Untick a single date to skip it without deleting it.

Five dates are there already:

| Date | When | Shows |
|---|---|---|
| Winter | 1 December to the end of February | Random from *Winter* |
| Christmas | 20 to 26 December | Winter Post |
| New Year | 30 December to 2 January | Random from *New Year* |
| Easter | 3 days before Easter Sunday to the day after | Meadow |
| Summer | 1 June to 31 August | Random from *Summer* |

**Add a date** makes your own, and **Edit** opens one. A date has a name, something to show, and comes back in one of three ways:

- **Every year**, from one day to another. It may cross New Year. A period that ends on 29 February ends on the 28th in other years.
- **Around Easter**, from a number of days before Easter Sunday to a number of days after, up to 60 each way. Easter Sunday itself is always part of it.
- **Once**, between two dates with a year. Good for an anniversary or an event.

The first and the last day both count.

**When dates overlap, the shortest one counts.** Winter lasts three months and Christmas a week, so Christmas goes first, and winter comes back on 27
December. If two are equally long, the one higher in the list counts.

**The year ahead** shows the result, so you can see whether the dates work together:

![The year ahead](images/year.webp)

## Groups

![Five groups of themes](images/groups.webp)

A group is a set of themes to choose from at random. Everyday and every date in the calendar can use one. *Winter*, *New Year*, *Summer*, *Calm* and
*Colourful* are there already; change them, or use **Add a group**.

Random is fair: every theme of a group has its turn before one comes back, and none is shown twice in a row. Only with *For each visitor* is it really
by chance.

A group that is used by the everyday look or by a date shows **In use** and cannot be deleted. Choose something else there first.

## Themes and backgrounds you like

![Three themes, with the backgrounds of Moo unfolded](images/themes.webp)

Every theme has a card with its colours, light on the left and dark on the right. Unfold **Sign-in backgrounds** to tick the ones you like, one by one or
a whole kind at once.

This is only about random choices. A background you unticked can still be chosen by name for the everyday look or for a date. At least one has to stay
ticked for each theme.

Six themes, those for winter and summer, have no list. They come with a scene of their own, by day and by night.

[All themes and backgrounds](themes.md)

## Preview

![A preview of the theme Fold](images/preview.webp)

**Preview** opens the sign-in page in full, with your own logo and name, and the animation running. Change the theme, the background, and light or dark
at the top to look around. Nobody else sees it, and nothing is saved.

## Saving

Nothing changes in mailcow until you press **Save** in the bar at the bottom. Until then, the pictures and the lists on the page show how it will be with
your changes. **Discard** goes back to what is saved.

After saving, everybody gets the new look when they open or reload a page.

## When mailcow's own list decides

mailcow has a theme list too, under **System > Configuration > Options > Customize**. A theme chosen there goes before Themer, and the page tells you:

![mailcow's own theme list decides right now](images/mailcow-list.webp)

**Let Themer decide** sets mailcow's list back to *Default*, which is what Themer needs. The other way round, choosing a theme in mailcow's list is the
quickest way to stop Themer for a while. Your settings stay.

## What your users see

- **The mailcow pages** in the colours, font and shapes of the theme: signing in, their own settings, and all pages for administrators.
- **The animated background** on the sign-in pages only. The winter themes also have a little snow on the other pages.
- **Webmail** in the same colours: mail, calendar, contacts and settings. HTML mail and the text people write stay on white, because they are made for
  it. Calendar colours stay the ones each person chose.
- **Your logo** in the colours of the theme, if it is an SVG. The one stored in mailcow is not changed. A PNG or JPEG is shown as it is.
- **Light or dark** as each person chose in mailcow, or as their device asks for. Themer adds that to webmail, which has no dark mode of its own.

Emails, mail programs and phones are not affected.

## Examples

**One calm look all year.** Everyday: *One theme*, Fold or Slate, with a background you like. Leave the calendar off.

**A company birthday.** Add a date that comes back *Every year*, from and to the same day, showing Confetti. It is shorter than any season, so it always goes first.

**Something new every morning.** Everyday: *Random from a group*, *Colourful*. Random choices change: *Every day*. Untick the backgrounds you do not want.

**Only at Christmas.** Everyday: *mailcow's standard look*. Follow the calendar, and untick every date but Christmas.
