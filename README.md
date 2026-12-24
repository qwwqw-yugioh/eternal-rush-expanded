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
- 75 selectable products in Get Cards once unlocked, including 24 added side products. Original full-card artwork restored.

Expanded fits within 32 MiB and has been tested on mGBA. It does not require a modified emulator.

## Download and play

[Download Expanded v1.0.2 (one-stop BPS)](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.2/Eternal-Rush-Expanded-v1.0.2.bps) and apply it directly to the original **USA** ROM of Yu-Gi-Oh! The Eternal Duelist Soul using a BPS patcher, such as [ROM Patcher JS](https://www.marcrobledo.com/RomPatcher.js/). No other patch is required.

Alternatively, download the `apply.py` installer from the [v1.0.2 release](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/tag/expanded-v1.0.2), place it next to the BPS and run:

```sh
python apply.py "Yu-Gi-Oh! - The Eternal Duelist Soul (USA).gba" "Eternal-Rush-Expanded.gba"
```

Open the patched ROM in mGBA. Back up your existing save before experimenting.

### Already playing Expanded v1.0.1?

[Download the incremental v1.0.2 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.2/Expanded-v1.0.1-to-v1.0.2.bps) and apply it **to the already-patched Expanded v1.0.1 ROM**, not the clean USA ROM. Back up your save first.

This update restores the missing full-card artwork with shared frames, adds 24 side products to Get Cards with their printed lists and artwork, and fixes the misplaced cards in older product pools.

[Restored artwork](screenshots/11-restored-artwork.png) · [Example side product](screenshots/12-side-pack.png)

### Already playing Expanded v1.0?

First apply the [v1.0 to v1.0.1 hotfix](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/hotfixes/Expanded-v1.0-card-frame-hotfix.bps), then the v1.0.1 to v1.0.2 incremental patch above. Alternatively patch a clean USA ROM with the one-stop patch.

### Optional all-cards starter save

[Download the all-cards starter save](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/extras/Eternal-Rush-Expanded-All-Cards.sav). Start the normal campaign from the beginning with three copies of every deckable card, including those in the starter deck. Rename the save to match your ROM's base filename and place it in the emulator's save location. Back up your existing save first; this is a separate new save, not an update to your current progress.

### ROM checksums

| File | SHA-256 |
| --- | --- |
| Clean USA ROM | `1085ec7471106d1507ca205c29d424ceb46159fa6392ec4fa2c41c6072ae3a98` |
| v1.0.2 one-stop BPS | `556b6bb7767049706fa97f2b420052851c1811f11cc1d812621f6583261491ef` |
| v1.0.1 to v1.0.2 BPS | `1134704e6321f1beb7db1104d08f83ef5db7c87d28d9e48964937cf1a5ece92f` |
| Patched v1.0.2 ROM | `5c6eeb293c026b730ee3b6c2fc86ef6b722588388960c7e5388cfe2277c14afd` |

## What's next?

A separate Definitive Edition is in development, with anime and manga-exclusive cards, more opponents and campaign content, and a harder difficulty option.

## Credits

- Original Eternal Rush: pcorbel.
- eds-decomp, Project Ignis / EDOPro and Yuggidrasil, as credited by the upstream project.
- Expanded development by the independent project team.

Yu-Gi-Oh! and Rush Duel belong to their respective rights holders. This is a free, unofficial fan project, not affiliated with Konami or the original ROM hack's author. No original game ROM is distributed.
