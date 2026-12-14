# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Leaderboard rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Nebulanime/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Bounty reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Nebulanime/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable, paste-ready studio product-photo prompt: every photographic slot
(lighting, background, angle, lens, style) is locked in, with only a 1-2 word
product swap needed and a filled example included. 652 characters, 86 words.

> FORMULA: Studio photo of [product: material/colour], fills 80% of frame, centred on [background: seamless matte #F7F7F7], [angle: 45° three-quarter, eye-level], [lens: 85mm, f/8, tack-sharp], [lighting: large softbox upper-left, white fill card right, soft shadow beneath], [style: clean e-commerce hero, true colour, no props/text/people/watermark], 4K.
> EXAMPLE: Studio photo of a matte sage ceramic mug, fills 80% of frame, centred on seamless matte #F7F7F7, 45° three-quarter eye-level, 85mm f/8 tack-sharp, large softbox upper-left, white fill card right, soft shadow beneath, clean e-commerce hero, true colour, no props/text/people/watermark, 4K.

## Usage

```sh
python3 main.py
```

Writes the exact entry text to `/output/entry.txt` (no trailing newline) after
validating the 780-character and 119-word limits.
