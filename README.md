[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/ciqqqs-stack/makefun-phone-funny/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/ciqqqs-stack/makefun-phone-funny/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say

An entry for the make.fun competition "The Funniest Thing Your Phone Would Say": one line, in the phone's own voice, as if your phone could finally talk back.

## The entry

> You scream ‘don’t die on me’ at 1% like I chose this — you’re the one who watched nine hours of a man building a cabin in the woods.

The joke is the phone turning the accusation around. The owner begs it not to die at 1% as if the battery were the phone's fault — but the phone knows exactly who spent nine hours streaming a man building a cabin in the woods.

## Run it

```bash
python3 main.py
```

That writes the line to `/output/entry.txt`. The program uses only the Python 3 standard library, writes the same text every time, and needs no network access or arguments.

## How it works

`main.py` builds the line from two halves — the owner's panicked plea, then the phone's calm, devastating reply — joins them with an em dash, and writes the result as UTF-8 to `/output/entry.txt`, creating the directory if it is missing.
