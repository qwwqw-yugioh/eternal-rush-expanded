# Eternal Rush: Expanded

An expansion of [Eternal Rush](https://github.com/pcorbel/eternal-rush-release) by pcorbel, the Rush Duel ROM hack of Yu-Gi-Oh! The Eternal Duelist Soul for the GBA.

## Features

- 3,299 Rush Duel cards, including the revealed KP28 cards.
- 35 opponents, each with five deck variants.
- Improved card effects and support for Fusion, Ritual, Union and Maximum Summons.
- Updated opponent decks and dueling AI. Custom Opponent mode lets you give the game a deck to play against you.
- 32 saved deck slots, card search and an expanded collection.
- New opponents, character art, duel themes and Maximum Summon visuals.
- The full campaign, including the ending and postgame.

Expanded fits within 32 MiB and has been tested on mGBA. It does not require a modified emulator.

## Download and play

[Download Expanded v1.0.1 (one-stop BPS)](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.1/Eternal-Rush-Expanded-v1.0.1.bps) and apply it directly to the original **USA** ROM of Yu-Gi-Oh! The Eternal Duelist Soul using a BPS patcher, such as [ROM Patcher JS](https://www.marcrobledo.com/RomPatcher.js/). No other patch is required; the card-detail hotfix is already included.

Alternatively, download the `apply.py` installer from the [v1.0.1 release](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/tag/expanded-v1.0.1), place it next to the BPS and run:

```sh
python apply.py "Yu-Gi-Oh! - The Eternal Duelist Soul (USA).gba" "Eternal-Rush-Expanded.gba"
```

Open the patched ROM in mGBA. Start a new game or back up your existing save before experimenting.

### Already playing Expanded v1.0?

[Download the card-detail hotfix](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/hotfixes/Expanded-v1.0-card-frame-hotfix.bps) and apply it **to the already-patched Expanded v1.0 ROM**, not the clean USA ROM. Back up your save first. The update fills the empty card frames for cards that use the artwork-only fallback, adding names, card information and enhanced details while preserving original full-card scans where available. It remains within 32 MiB and makes no changes to saves or duel rules.

[Example updated card](screenshots/10-card-frame-hotfix.png)

### Optional all-cards starter save

[Download the all-cards starter save](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/extras/Eternal-Rush-Expanded-All-Cards.sav). Start the normal campaign from the beginning with three copies of every deckable card, including those in the starter deck. Rename the save to match your ROM's base filename and place it in the emulator's save location. Back up your existing save first; this is a separate new save, not an update to your current progress.

### ROM checksums

| File | SHA-256 |
| --- | --- |
| Clean USA ROM | `1085ec7471106d1507ca205c29d424ceb46159fa6392ec4fa2c41c6072ae3a98` |
| v1.0.1 one-stop BPS | `282226a7eca9dae71bbac55c2abdcbb6afefc0de2c83625d53a9dfb215015fa7` |
| Patched v1.0.1 ROM | `4ea81929e1db8d445f008f5c3c50476959d2e6f879f89b0d5c4bd1035bbe5ccb` |

## What's next?

A separate Definitive Edition is in development, with anime and manga-exclusive cards, more opponents and campaign content, and a harder difficulty option.

## Credits

- Original Eternal Rush: pcorbel.
- eds-decomp, Project Ignis / EDOPro and Yuggidrasil, as credited by the upstream project.
- Expanded development by the independent project team.

Yu-Gi-Oh! and Rush Duel belong to their respective rights holders. This is a free, unofficial fan project, not affiliated with Konami or the original ROM hack's author. No original game ROM is distributed.
