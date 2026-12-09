# The Funniest Thing Your Phone Would Say

[![make.fun badge](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Naivexyz/phone-says/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/Naivexyz/phone-says/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty ($2 winner-takes-all).

## The line

> You tell three different people "I'm going to bed now" and then open me again -- at this point I'm not your phone, I'm your alibi.

130 characters, one line, no URL.

## Why this line is good

- **Specific, not generic.** It names a concrete nightly ritual everyone recognises -- telling people goodnight, then unlocking the phone again -- instead of a vague joke about battery or screen time.
- **A twist in the second half.** The phone stops being a device and reframes itself as an accomplice ("your alibi"), which is the laugh: the object accuses its owner.
- **Voice.** It is written as the phone talking back, which is exactly what the prompt asks for: the funniest thing *your phone* would say.
- **Relatable and clean.** No profanity, no meme reference that dates it, no setup the reader has to decode.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a constant, self-checks it (non-empty, single line, no URL, no control characters, at most 200 characters), then writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`) and chmods only that file to 0644. After writing, it reads the file back and asserts the contents match the line exactly, so a truncated or mangled write fails loudly instead of submitting a broken entry.

The competition is judged in blind rounds and only the latest entry counts, so this single polished line is the whole submission.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
