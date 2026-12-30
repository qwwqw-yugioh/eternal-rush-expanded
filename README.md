# Eternal Rush: Expanded

An expansion of [Eternal Rush](https://github.com/pcorbel/eternal-rush-release) by pcorbel, the Rush Duel ROM hack of Yu-Gi-Oh! The Eternal Duelist Soul for the GBA.

## Features

- 3,299 Rush Duel cards, including the revealed KP28 cards.
- 35 opponents, each with five deck variants.
- Improved card effects and support for Fusion, Ritual, Union and Maximum Summons.
- Updated opponent decks and dueling AI. Custom Opponent mode lets you give the game a deck to play against you.
- 32 saved deck slots, card search and an expanded collection.
- New opponents, character art, duel themes and Maximum Summon visuals.
- Upstream 1.3 integration: updated interface, historical rules, 4000/8000 LP, Fast duel speed, Shop, rival levels, per-deck records, filters, saved-deck duels and upgraded card effects.
- The full campaign, including the ending and postgame.
- 75 selectable products in Get Cards once unlocked, including 24 added side products. Full-card source images for all 3,299 cards, stored as 64-color indexed renders.

Expanded fits within 32 MiB and has been tested on mGBA. It does not require a modified emulator.

## Download and play

[Download Expanded v1.0.17 (one-stop BPS)](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.17/Eternal-Rush-Expanded-v1.0.17.bps) and apply it directly to the original **USA** ROM of Yu-Gi-Oh! The Eternal Duelist Soul using a BPS patcher, such as [ROM Patcher JS](https://www.marcrobledo.com/RomPatcher.js/). No other patch is required.

Alternatively, download the `apply.py` installer from the [v1.0.17 release](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/tag/expanded-v1.0.17), place it next to the BPS and run:

```sh
python apply.py "Yu-Gi-Oh! - The Eternal Duelist Soul (USA).gba" "Eternal-Rush-Expanded.gba"
```

Open the patched ROM in mGBA. Back up your existing save before experimenting.

### Already playing Expanded v1.0.16?

[Download the incremental v1.0.17 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.17/Expanded-v1.0.16-to-v1.0.17.bps) and apply it to your already-patched Expanded v1.0.16 ROM. Speeds up lossless card artwork decoding and graphics processing, with no change to the card pool or duel rules. Back up your save first.

### Already playing Expanded v1.0.15?

[Download the incremental v1.0.16 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.16/Expanded-v1.0.15-to-v1.0.16.bps) and apply it to your already-patched Expanded v1.0.15 ROM. Fixes hand miniature flicker, stretched cursor graphics, and stray Legend badge pixels; adds the version to the title screen. Then apply v1.0.17. Back up your save first.

### Already playing Expanded v1.0.14?

[Download the incremental v1.0.15 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.15/Expanded-v1.0.14-to-v1.0.15.bps) and apply it to your already-patched Expanded v1.0.14 ROM. Nullstrike Dragon Zerogias is now also available in KP13; its KP14 availability is retained. Promo cards are included through Customize → Get Cards. Then apply v1.0.16 and v1.0.17. Back up your save first.

### Already playing Expanded v1.0.13?

[Download the incremental v1.0.14 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.14/Expanded-v1.0.13-to-v1.0.14.bps) and apply it to your already-patched Expanded v1.0.13 ROM. This is the upstream 1.3 integration update; existing saves were verified in mGBA. Then apply v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

For any older version, apply each incremental patch in order through v1.0.14, then v1.0.15, v1.0.16 and v1.0.17, or use the clean-ROM one-stop BPS.

### Already playing Expanded v1.0.12?

[Download the incremental v1.0.13 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.13/Expanded-v1.0.12-to-v1.0.13.bps) and apply it to your already-patched Expanded v1.0.12 ROM. Fixes activating Set Field Spells, Fusion capacity checks, incorrect monster stats on Spell/Trap cards, missing Requirement text, and the reward pack collection display. Then apply v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.11?

[Download the incremental v1.0.12 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.12/Expanded-v1.0.11-to-v1.0.12.bps) and apply it to your already-patched Expanded v1.0.11 ROM. Corrects follow-up effects when a monster’s battle position is protected from changing. Then apply v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.10?

[Download the incremental v1.0.11 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.11/Expanded-v1.0.10-to-v1.0.11.bps) and apply it to your already-patched Expanded v1.0.10 ROM. Includes further Maximum, Special Summon, cost selection, and individual card-effect fixes. Then apply v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.9?

[Download the incremental v1.0.10 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.10/Expanded-v1.0.9-to-v1.0.10.bps) and apply it to your already-patched Expanded v1.0.9 ROM. Includes further Fusion, temporary monster control, Boundary-Crossing Blast Gate, Shield & Sword, Sword & Shield, and Transam Buster Linac fixes. Then apply v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.8?

[Download the incremental v1.0.9 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.9/Expanded-v1.0.8-to-v1.0.9.bps) and apply it to your already-patched Expanded v1.0.8 ROM. Includes accumulated Fusion, Ritual, Maximum, battle and card-effect fixes. Then apply v1.0.10 through v1.0.17 in order. Back up your save first.

### Already playing Expanded v1.0.7?

[Download the incremental v1.0.8 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.8/Expanded-v1.0.7-to-v1.0.8.bps) and apply it to your already-patched Expanded v1.0.7 ROM. Fixes Special Summons into free outer Monster Zones during Maximum Mode. Then apply the v1.0.9 and v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.6?

[Download the incremental v1.0.7 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.7/Expanded-v1.0.6-to-v1.0.7.bps) and apply it to your already-patched Expanded v1.0.6 ROM. Corrects monster frames, Spell/Trap subtype icons, and deck product titles. Then apply the v1.0.8, v1.0.9 and v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.5?

[Download the incremental v1.0.6 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.6/Expanded-v1.0.5-to-v1.0.6.bps) and apply it to your already-patched Expanded v1.0.5 ROM. Fixes outside-zone monsters disappearing when Tributing a Maximum and another monster, and a related Maximum side-zone capacity issue. Existing saves remain compatible. Then apply the v1.0.7, v1.0.8, v1.0.9 and v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17.

### Already playing Expanded v1.0.4?

[Download the incremental v1.0.5 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.5/Expanded-v1.0.4-to-v1.0.5.bps) and apply it to your already-patched Expanded v1.0.4 ROM. This replaces generated card faces with full source renders for all 3,299 cards. Then apply the v1.0.6, v1.0.7, v1.0.8, v1.0.9 and v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

### Already playing Expanded v1.0.3?

[Download the incremental v1.0.4 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.4/Expanded-v1.0.3-to-v1.0.4.bps) and apply it to your already-patched Expanded v1.0.3 ROM. This fixes selecting, viewing, activating and Tributing monsters in the outer zones while a Maximum is present. Your save remains compatible. Then apply the v1.0.5, v1.0.6, v1.0.7, v1.0.8, v1.0.9 and v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17.

### Already playing Expanded v1.0.2?

[Download the incremental v1.0.3 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.3/Expanded-v1.0.2-to-v1.0.3.bps) and apply it to your already-patched Expanded v1.0.2 ROM. The update fixes summon and attack artwork, newer card frames, command-menu artwork clipping, Legend limits, the Ritual filter, and OuTerverSe Jumble Recovery. Then apply the v1.0.4 through v1.0.10 patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17.

### Already playing Expanded v1.0.1?

[Download the incremental v1.0.2 patch](https://github.com/qwwqw-yugioh/eternal-rush-expanded/releases/download/expanded-v1.0.2/Expanded-v1.0.1-to-v1.0.2.bps) and apply it **to the already-patched Expanded v1.0.1 ROM**, not the clean USA ROM. Then apply the v1.0.3, v1.0.4, v1.0.5, v1.0.6, v1.0.7, v1.0.8, v1.0.9 and v1.0.10 incremental patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Back up your save first.

The v1.0.2 update restores the missing full-card artwork with shared frames, adds 24 side products to Get Cards with their printed lists and artwork, and fixes the misplaced cards in older product pools.

[Restored artwork](screenshots/11-restored-artwork.png) · [Example side product](screenshots/12-side-pack.png)

### Already playing Expanded v1.0?

First apply the [v1.0 to v1.0.1 hotfix](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/hotfixes/Expanded-v1.0-card-frame-hotfix.bps), then the v1.0.1 to v1.0.2 and v1.0.2 to v1.0.3 and v1.0.3 to v1.0.4 and v1.0.4 to v1.0.5 and v1.0.5 to v1.0.6 and v1.0.6 to v1.0.7 and v1.0.7 to v1.0.8 and v1.0.8 to v1.0.9 and v1.0.9 to v1.0.10 incremental patches above, followed by v1.0.11, v1.0.12, v1.0.13, v1.0.14, v1.0.15 and v1.0.16, then v1.0.17. Alternatively patch a clean USA ROM with the one-stop patch.

### Optional all-cards starter save

[Download the all-cards starter save](https://raw.githubusercontent.com/qwwqw-yugioh/eternal-rush-expanded/main/extras/Eternal-Rush-Expanded-All-Cards.sav). Start the normal campaign from the beginning with three copies of every deckable card, including those in the starter deck. Rename the save to match your ROM's base filename and place it in the emulator's save location. Back up your existing save first; this is a separate new save, not an update to your current progress.

### ROM checksums

| File | SHA-256 |
| --- | --- |
| Clean USA ROM | `1085ec7471106d1507ca205c29d424ceb46159fa6392ec4fa2c41c6072ae3a98` |
| v1.0.17 one-stop BPS | `74959ada77cf45b55ff9779bdda9bb18604c605ddd3aa5e1a42d0ead5816be51` |
| v1.0.16 to v1.0.17 BPS | `8115ecf6e9651f8db211edc5b63cc827323e5c29a1d1bec30111d5c0681a8393` |
| Patched v1.0.17 ROM | `609394359930013451bc62ff202defbeb81511243dd135132b84768165326380` |
| v1.0.16 one-stop BPS | `1247045f321660e999ec6744a96ca630ff7072d26b86decb2cf1d5c5c3ab2f77` |
| v1.0.15 to v1.0.16 BPS | `7b6c51690acc07ede9af7c7b436def9bf882131bb9c7cc652d85bc95a3b39e1f` |
| Patched v1.0.16 ROM | `f9a690a81ab457e44b3930c55538bcf6bbdcef679fcaa67a3655394c1460fb70` |
| v1.0.15 one-stop BPS | `2044a7336147162c2f08a5a8f57286253f204a29336d2bc9489e33cdfb229bad` |
| v1.0.14 to v1.0.15 BPS | `e07aa6fc39db1122fbf9188526342bb8e75916f997c03ff7510b305373b045b0` |
| Patched v1.0.15 ROM | `5369bb1ce64dae0296b956977a37d8fe762f0c5a144d55847b3bfe37311b89a9` |
| v1.0.14 one-stop BPS | `85468eba4f746d59079ab885c31b500801ce74afb76dbd9113f27455d2d011f2` |
| v1.0.13 to v1.0.14 BPS | `5a4be80774f19bf510c85fa03aa2bef3057fc633c80a9e3a89debc4b6fff6e19` |
| Patched v1.0.14 ROM | `3b7089798020ca61712bf823a759056c003c554571e9bf9471e829bd92571eb8` |
| v1.0.13 one-stop BPS | `3a0eb2da229be5a91330a794b5ae7c40b0497e9f12f4a39801be19217c2df70f` |
| v1.0.12 to v1.0.13 BPS | `887f9c390463fdea027874a2427ba022f520392140c83ec20f11f3570c11f6ab` |
| Patched v1.0.13 ROM | `3b1a960ee07272fd8900cb0a18726806386fc557a34f2a7b9cf355597fedccc0` |
| v1.0.12 one-stop BPS | `305ef534c59e031ad0403c42d2c4df999678d5ef3ca4b7b12c8ea6f6a0b40825` |
| v1.0.11 to v1.0.12 BPS | `43a3696b2ce18ea8e66b40df66b64df6f2d5cc3aaea223effbdafa268f3f02ab` |
| Patched v1.0.12 ROM | `0a8be8b82681c7dbd5ee90d7e89b4247c1123af1a05163636d8fe33157175d40` |
| v1.0.9 one-stop BPS | `c4e1851b545aaf856ffd657c2ae74908dfb9a0c032755011fb5755167566b6e9` |
| v1.0.8 to v1.0.9 BPS | `8571451ebec64646bad2364693d6e9e75d9cc88236d400064d9de68d31784983` |
| Patched v1.0.9 ROM | `a00d46e0df6ad7f88879a5da90762261747d57e815bc682a9efdc063d8d5f95b` |
| v1.0.8 one-stop BPS | `71fc81d68a02563ededd9aae08586d84859c914c3f7f63e8189c6a204dcd9ce9` |
| v1.0.7 to v1.0.8 BPS | `8009e0ad3532e7a55a36ffef7a30256605b5f7abaabfa8cfc251ef4805f4bd10` |
| Patched v1.0.8 ROM | `eb2c194f4ed5c6cf9b89d615d23cfe524b9c9ef32e658f543487c054fdaa541c` |
| v1.0.7 one-stop BPS | `4f14b32aea5feef4de4aab4cdd26cf9c57ffe92a1869e5958d4aee228ef3230b` |
| v1.0.6 to v1.0.7 BPS | `85b8c34e666c92f3071ea37e98ebed495a73ebd666b01bc150435a42be657162` |
| Patched v1.0.7 ROM | `7cb5144b67fb895745fc8399ee129b9dedbe29bf64179a17b0a2f80bda5f35a8` |
| v1.0.6 one-stop BPS | `e61916a9a9df28ddceaf028360023951f56a97f4ca3bcb60e59e739520924f0e` |
| v1.0.5 to v1.0.6 BPS | `44ef92761b53c199ec09841f93ea7e37b176d1b00dbe83234c29aa5f633d4989` |
| Patched v1.0.6 ROM | `61108b1f599b6617a11789c9c21a413a11f1561590c3c03364461f21e863ee74` |
| v1.0.5 one-stop BPS | `d43f2dc4d9101799bcf15cc5394cb20682f3ddb20f00c65c3eb999deb67b13a1` |
| v1.0.4 to v1.0.5 BPS | `dcc776a36e44262adb35c09aadb01dc8a4d79962189d437b2cac984869477149` |
| Patched v1.0.5 ROM | `290df77134b1062d76881115188d195d7912b9c68d4afe47644868580b3f860e` |
| v1.0.4 one-stop BPS | `6e2a22a8efde4b035d1836388495e995ed6f5d8aa2c010048319184a9e07eb46` |
| v1.0.3 to v1.0.4 BPS | `8ef789713ea81fc1fe48048268391bb4b495dd4ba2acf4f91375bc9c049fda00` |
| Patched v1.0.4 ROM | `22fef2a54c5354d1c9edf54cce10680420e67a65bbb9586fb3e76fbacff150cf` |
| v1.0.3 one-stop BPS | `ff8fbdf88de2c9e9c26bc769b16fdeceb2d1df80b5cccfb365478805b8446ef3` |
| v1.0.2 to v1.0.3 BPS | `0edcbdac870248dffe10b81ce6f5841d7f2bff6a1126d469fb7ccea63b00e9c4` |
| v1.0.1 to v1.0.2 BPS | `1134704e6321f1beb7db1104d08f83ef5db7c87d28d9e48964937cf1a5ece92f` |
| Patched v1.0.3 ROM | `4285dc14de21a46969b85fb672713ba220ba962b7f076c28f790d15dcbe63f7e` |

## What's next?

A separate Definitive Edition is in development, with anime and manga-exclusive cards, more opponents and campaign content, and a harder difficulty option.

## Credits

- Original Eternal Rush: pcorbel.
- eds-decomp, Project Ignis / EDOPro and Yuggidrasil, as credited by the upstream project.
- Full-card source images: upstream Eternal Rush, [Rush-HD-Pictures](https://github.com/Yoshi80/Rush-HD-Pictures) and [Yugipedia](https://yugipedia.com/).
- Expanded development by the independent project team.

Yu-Gi-Oh! and Rush Duel belong to their respective rights holders. This is a free, unofficial fan project, not affiliated with Konami or the original ROM hack's author. No original game ROM is distributed.
