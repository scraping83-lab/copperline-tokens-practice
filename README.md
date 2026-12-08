# copperline-tokens

Copperline Payments builds its product interface from the design tokens in `tokens.json`: colors, the text-on-background pairings the interface is allowed to use, the type scale and the spacing scale. `templates/styleguide.html` is the brand page the style guide is rendered into.

Last quarter a banner shipped with the accent color behind white text at a contrast nobody had measured, and support handled a week of "I can't read this" tickets. From now on no change to the tokens merges unless every text-on-background pairing meets WCAG AA contrast (4.5:1) and every pairing refers to a token that exists. The style guide is rebuilt from the tokens on every change and published from this repository.
