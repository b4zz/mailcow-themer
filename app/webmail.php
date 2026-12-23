<?php
// What nginx adds after SOGo's own colours (theme-default.css): the colours of the look that mailcow shows now, and SOGo's
// rules written with them. Nothing without a theme, so the webmail then looks as it always did.

ob_start();
require __DIR__ . '/colours.php';
if (ob_get_length()) readfile(THEMER_LOOKS . '/webmail.css');
ob_end_flush();
