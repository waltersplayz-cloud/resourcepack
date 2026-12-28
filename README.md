# Tasty Treats — Minecraft Java 26.2

Custom edible foods for a Paper 26.2 server: **Burger**, **Orange Juice**, and **Grilled Cheese**. Each one has its own 32×32 pixel-art model, a proper item name, tooltip lore, food values, and a 3-minute effect.

![Tasty Treats preview](docs/preview.png)

## Download

| File | Direct download |
| --- | --- |
| Resource pack (ZIP) | **[Download TastyTreats-ResourcePack-26.2.zip](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-ResourcePack-26.2.zip)** |
| Paper plugin (JAR) | **[Download TastyTreats-Plugin-26.2.jar](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-Plugin-26.2.jar)** |

These links open the file directly, so the browser downloads it. You can also open the [repository home page](https://github.com/waltersplayz-cloud/resourcepack) and use the files in [`dist/`](dist/).

- Resource pack SHA-1: `f0c26618b9a1cc50e43affd9fe1638df1949accc`
- Resource pack package format: **88** (Minecraft Java **26.2** only)
- Plugin API version: **26.2** (Paper 26.2, Java 25)

## What each food does

All effects last **3:00**. Every food can be eaten even when you are full, and every stack holds **16** items.

| Food | How to use it | Effect for 3 minutes | Hunger restored |
| --- | --- | --- | --- |
| **Burger** | Eat (1.8 s) | **+35% size**, **-25% movement speed**, **+8 max health (4 extra hearts)** | 10 |
| **Orange Juice** | Drink (1.6 s) | **-30% size**, **+35% movement speed** | 4 |
| **Grilled Cheese** | Eat (2.0 s) | **-35% movement speed**, **Regeneration I** | 8 |

Rules:

- Only one food effect is active at a time. Eating a different food replaces the old effect. Eating the same food refreshes the 3:00 timer.
- The timer keeps running while you are offline and survives a server restart. Log back in to get the remaining time.
- Dying or drinking milk clears the active food effect.
- Temporary max health is clamped back to normal when the Burger effect ends, so you cannot stay above 20 HP.

The in-game lore matches these numbers:

- Burger: `+35% Size`, `-25% Movement Speed`, `+8 Max Health (4 hearts)`, `Duration: 3:00`
- Orange Juice: `-30% Size`, `+35% Movement Speed`, `Duration: 3:00`
- Grilled Cheese: `-35% Movement Speed`, `Regeneration I`, `Duration: 3:00`

## Setup

Requirements:

- **Paper 26.2** (or a Paper fork) running **Java 25**. Paper 26.2 requires Java 25.
- Minecraft Java Edition **26.2** clients.
- The item command is OP-only by default. Grant the permission below if you use a permissions plugin.

### 1. Install the plugin

1. Download **[TastyTreats-Plugin-26.2.jar](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-Plugin-26.2.jar)**.
2. Put it in your server's `plugins/` folder.
3. Restart the server. Check the console for: `TastyTreats enabled: 3 custom foods, 3-minute effects, Paper 26.2.`

### 2. Install the resource pack

Pick one option.

**Option A — each player installs it (easiest):**

1. Download **[TastyTreats-ResourcePack-26.2.zip](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-ResourcePack-26.2.zip)**. Do not unzip it.
2. Put the ZIP in `.minecraft/resourcepacks/`.
3. In game, open **Options → Resource Packs**, enable **Tasty Treats**, and put it above any other pack that changes cookies.

**Option B — the server sends the pack to players:**

Add these two lines to `server.properties`:

```properties
resource-pack=https://raw.githubusercontent.com/waltersplayz-cloud/resourcepack/main/dist/TastyTreats-ResourcePack-26.2.zip
resource-pack-sha1=f0c26618b9a1cc50e43affd9fe1638df1949accc
```

Restart the server. Players get a resource pack prompt when they join. Add `require-resource-pack=true` only if you want to force the pack. If GitHub is slow or blocked for your players, upload the same ZIP to your own web host and change the URL.

### 3. Give the food in game

```text
/customfoods give <player> <food> [amount]
```

Examples:

```text
/customfoods give Steve burger 2
/customfoods give Steve orange_juice 1
/customfoods give Steve grilled_cheese 3
```

- Foods: `burger`, `orange_juice`, `grilled_cheese`.
- Amount: `1` to `64`. Larger amounts are split into stacks of 16. Leftovers drop at the player's feet if their inventory is full.
- Hold right-click for 1.6–2.0 seconds to eat or drink.
- `/customfoods list` shows every food and its effect.
- Command aliases: `/food` and `/cfood`.
- From the server console, leave out the leading `/`.

## How the custom data works

- The base item is **`minecraft:cookie`**.
- The resource pack overrides only the cookie item definition. It uses a `minecraft:select` on `minecraft:custom_model_data` (`strings[0]`):
  - `burger` → `foodpack:item/burger`
  - `orange_juice` → `foodpack:item/orange_juice`
  - `grilled_cheese` → `foodpack:item/grilled_cheese`
  - anything else → the normal vanilla cookie model (`minecraft:item/cookie`)
- So a normal cookie looks and works exactly like a vanilla cookie. Only a cookie with one of those custom model data strings gets a new look.
- The plugin builds each custom item with:
  - `minecraft:custom_model_data={strings:["burger"]}` (or the matching food id) for the model,
  - `minecraft:custom_data={tastytreats:{food:"burger"}}` as the server-side marker,
  - a non-italic custom name and lore,
  - custom `minecraft:food`, `minecraft:consumable`, and `max_stack_size=16` components.
- When a player finishes eating a marked item, the plugin applies the timed attribute modifiers and, for Grilled Cheese, Regeneration I.

**Why is a plugin included?** A resource pack can only change how items look. It cannot make an item give effects, add custom lore, or set attributes. The plugin supplies the edible behavior, name, lore, and 3-minute effects. You need both for the full experience.

## Commands and permissions

| Command | What it does |
| --- | --- |
| `/customfoods give <player> <food> [amount]` | Gives custom food items to an online player. |
| `/customfoods list` | Lists the foods and their effects. |
| `/food ...`, `/cfood ...` | Aliases for `/customfoods`. |

| Permission | Default | Allows |
| --- | --- | --- |
| `tastytreats.command` | OP | Use `/customfoods` and `/customfoods list`. |
| `tastytreats.give` | OP | Use `/customfoods give`. Includes `tastytreats.command`. |

## Verification

- Built and tested on **Paper 26.2 build 135** with **Java 25**.
- A live-server test plugin ran **93 checks with 0 failures**: item components, names, lore, stack size, custom data round-trip after serialization, all attribute values, replacement of old effects, 3-minute expiry, logout/restart restore, death cleanup, and offline timers.
- The resource pack was checked against the vanilla 26.2 client jar: item definition folder (`assets/minecraft/items/`), model folder, pack format 88, `minecraft:select` on `custom_model_data`, 32×32 RGBA textures, and 128×128 pack icon.
- The resource pack was **not** opened in a graphical Minecraft client during these tests. If the models do not appear, make sure the pack is enabled in game and is above other packs that edit cookies.

## Troubleshooting

- **Items look like normal cookies:** Enable the resource pack. If another pack changes cookies, move Tasty Treats above it.
- **The resource pack shows as incompatible:** Check that the client is Minecraft Java **26.2**. This pack declares format `88` only. Minecraft 26.3 uses format 97.1 and needs an updated pack header.
- **`/customfoods` is unknown:** Check that the plugin JAR is in `plugins/` and the server log shows `TastyTreats enabled`. Make sure you are on Paper 26.2 with Java 25.
- **Food shows the right model but has no lore or special effect:** Use `/customfoods give ...`. A manually created cookie with only `custom_model_data` has the custom texture, but the plugin's name, lore, and full item data come from its own give command. (A manually tagged cookie with that custom model data string still triggers the effect when eaten, but it will not have the custom name or lore.)
- **Effect disappeared:** You died, drank milk, or 3 minutes passed. Re-eat the food to start a new 3:00 timer.

## Repository layout

```text
resourcepack/                     Source resource pack (pack.mcmeta, pack.png, assets/)
plugin/                           Maven project for the Paper 26.2 plugin
tools/generate_art.py             Regenerates the 32×32 textures, pack icon, and preview
tools/fonts/                      Fonts used for docs/preview.png (SIL OFL, licenses included)
docs/preview.png                  Preview image used in this README
dist/TastyTreats-ResourcePack-26.2.zip   Ready-to-use resource pack
dist/TastyTreats-Plugin-26.2.jar         Ready-to-use plugin
```

### Build from source

Use Java 25 and Maven 3.9+:

```bash
mvn -f plugin/pom.xml clean package
```

The plugin JAR is written to `plugin/target/TastyTreats-1.0.0.jar`. The Maven build also runs the unit tests.

To rebuild the textures, pack icon, and preview image:

```bash
python3 -m venv .venv
.venv/bin/pip install pillow
.venv/bin/python tools/generate_art.py
```

To rebuild the downloadable ZIP after changing the pack:

```bash
(cd resourcepack && zip -r ../dist/TastyTreats-ResourcePack-26.2.zip pack.mcmeta pack.png assets)
```
