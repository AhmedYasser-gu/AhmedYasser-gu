# An invitation that survives a failed page load

A guest opens a link on the way out the door. The venue address matters more than the animated garden. How do you keep that address available when the browser can't finish loading the page?

[Download the offline demo](https://github.com/AhmedYasser-gu/AhmedYasser-gu/raw/refs/heads/main/case-studies/resilient-invitation/index.html) · [Read the HTML and CSS](index.html)

If GitHub shows the source, save it as `index.html`. Open the file in a browser. Switch to **Assets unavailable** and expand **Step-free access**. Both views use the same event details. The demo uses a fictional event and simulates the change with CSS, so it works offline with JavaScript disabled.

![The Open Studio demo with a load selector, event details and a chart comparing the document width before and after the fix](preview.png)

## The bug

I blocked the main stylesheet while leaving JavaScript enabled. The app still started and replaced readable HTML with an unstyled layout. On a 320 CSS pixel viewport in Edge and Firefox, that document measured 1,140 pixels across. A test with JavaScript disabled had missed the failure entirely.

## The fix

1. Generate a small HTML invitation from the same configuration as the React app. Give it independent styles and usable links.
2. Check for a marker defined in the main stylesheet before starting React. Keep the original invitation in place until the styled app commits.
3. If a reader has already focused a link, move focus to its visible equivalent when the app takes over. Load the optional Three.js artwork separately.

The second view adds a maintenance cost. Build checks compare the essential information across the HTML, sharing metadata and calendar to catch differences before release.

## Evidence from the implementation

| Lab check | Observed result |
| --- | --- |
| Block the main stylesheet at 320 CSS pixels | After the fix, the document fit at 320 in Edge, Firefox and WebKit. |
| Delay application startup and focus a link | Keyboard focus moved to the matching control on the interactive page. |
| Signal a very slow connection in Chromium | The illustration remained visible. The browser requested neither the 3D bundle nor the model files. |
| Check the release | 205 Node tests and 11 viewport sizes. The deployed HTML and sampled assets matched the expected build. |

These measurements describe the 9 December 2026 build. They measure behavior under controlled conditions. The downloadable demo illustrates the design decision and does not reproduce the production renderer.

## Reuse the test

Block the application stylesheet in browser developer tools, leave JavaScript enabled and reload. At a narrow width, compare the document's scroll width with its client width. Then delay the main script instead, tab to an essential link and check where focus lands after startup. Run both cases because each can fail independently.
