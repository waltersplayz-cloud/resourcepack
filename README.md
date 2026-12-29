# Tasty Treats — Minecraft Java 26.2 (Paper)

Custom foods and the best armor set for a **Paper 26.2** server: **Burger**, **Orange Juice**, **Grilled Cheese**, **Mozzarella Sticks**, **Block of Cheese**, and **Cheese Armor** (helmet, chestplate, leggings, boots). Each food has its own 32×32 pixel-art model, a proper item name, tooltip lore, food values, and a 3-minute effect. Cheese Armor has four item sprites, a custom worn cheese texture, maximum armor stats, and a full-set bonus.

Every food and every armor piece has a **crafting recipe**, and **`/customfoods` opens a custom chest menu** with all nine items, their recipes, and one-click giving.

![Tasty Treats preview](docs/preview.png)

## Download

> **You need BOTH files for the full experience.** The resource pack draws the five foods and the four Cheese Armor pieces, including the worn armor texture. The Paper 26.2 plugin makes them custom edible items and armor with names, lore, 3-minute effects, armor stats, and the set bonus. The plugin uses the Paper API and does **not** run on plain Spigot or Bukkit.

| File | Direct download | SHA-1 |
| --- | --- | --- |
| Resource pack (ZIP) | **[Download TastyTreats-ResourcePack-26.2.zip](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-ResourcePack-26.2.zip)** | `9de9944e6077124099d97ad5c358165d4aa71d28` |
| Paper plugin (JAR) | **[Download TastyTreats-Plugin-26.2.jar](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-Plugin-26.2.jar)** | `dadd8935bbb076f8567ed0bc5dfc09152976c96e` |

These links open the file directly, so the browser downloads it. You can also open the [repository home page](https://github.com/waltersplayz-cloud/resourcepack) and use the files in [`dist/`](dist/).

- Resource pack package format: **88** (Minecraft Java **26.2** only)
- Plugin API version: **26.2** (Paper 26.2, Java 25), plugin version **1.2.0**

## What each food does

All effects last **3:00**. Every food can be eaten even when you are full, and every stack holds **16** items.

| Food | How to use it | Effect for 3 minutes | Hunger restored |
| --- | --- | --- | --- |
| **Burger** | Eat (1.8 s) | **+35% size**, **-25% movement speed**, **+8 max health (4 extra hearts)** | 10 |
| **Orange Juice** | Drink (1.6 s) | **-30% size**, **+35% movement speed** | 4 |
| **Grilled Cheese** | Eat (2.0 s) | **-35% movement speed**, **Regeneration I** | 8 |
| **Mozzarella Sticks** | Eat (1.2 s) | **+20% movement speed**, **+4 max health (2 extra hearts)** | 6 |
| **Block of Cheese** | Eat (2.2 s) | **-40% movement speed**, **+12 max health (6 extra hearts)** | 12 |

Rules:

- Only one food effect is active at a time. Eating a different food replaces the old effect. Eating the same food refreshes the 3:00 timer.
- The timer keeps running while you are offline and survives a server restart. Log back in to get the remaining time.
- If you log out while Burger or another max-health food is active, your extra current health is kept. For example, log out at 24/28 HP and log back in at 24/28 HP.
- Dying or drinking milk clears the active food effect.
- Temporary max health is clamped back to normal when the effect ends or is replaced, so you cannot stay above 20 HP.
- Grilled Cheese adds Regeneration I. It leaves an existing stronger effect (such as Regeneration II) alone, and it does not remove another effect when the food ends.

The in-game lore matches these numbers:

- Burger: `+35% Size`, `-25% Movement Speed`, `+8 Max Health (4 hearts)`, `Duration: 3:00`
- Orange Juice: `-30% Size`, `+35% Movement Speed`, `Duration: 3:00`
- Grilled Cheese: `-35% Movement Speed`, `Regeneration I`, `Duration: 3:00`
- Mozzarella Sticks: `+20% Movement Speed`, `+4 Max Health (2 hearts)`, `Duration: 3:00`
- Block of Cheese: `-40% Movement Speed`, `+12 Max Health (6 hearts)`, `Duration: 3:00`

## Cheese Armor — the best armor in the world

Cheese Armor is a four-piece set. Each piece uses a diamond armor base item, then replaces its stats, enchantments, durability, item model, and worn texture with cheese versions.

| Piece | Base item | Armor | Toughness | Knockback resistance | Extra enchantments |
| --- | --- | --- | --- | --- | --- |
| **Cheese Helmet** | `diamond_helmet` | +5 | +4 | +0.25 | Respiration III, Aqua Affinity I |
| **Cheese Chestplate** | `diamond_chestplate` | +11 | +7 | +0.25 | Thorns III |
| **Cheese Leggings** | `diamond_leggings` | +9 | +5 | +0.25 | Swift Sneak III |
| **Cheese Boots** | `diamond_boots` | +5 | +4 | +0.25 | Feather Falling IV, Depth Strider III, Soul Speed III |
| **Full set** | | **+30** | **+20** | **+1.00 (100%)** | Protection IV ×4 |

- Every piece also has **Protection IV**, **Unbreaking III**, and **Mending I** built in.
- Every piece is **Unbreakable**.
- **Minecraft 26.2 caps armor at 30, toughness at 20, and knockback resistance at 1.0.** The full set reaches every cap. For comparison, full netherite gives 20 armor, 12 toughness, and 0.4 knockback resistance.
- **Full set bonus:** while all four genuine pieces are worn, you get **Resistance II** (40% less damage) and **Fire Resistance**. The plugin checks the worn armor every 0.5 seconds and gives the bonus effects a 20-second duration. While the set stays complete, it renews them only when about 10 seconds remain, so the HUD timer stays steady.
- Take off any piece and the set bonus ends within 0.5 seconds. Put all four pieces back on and it returns.
- A stronger or clearly longer Resistance or Fire Resistance effect from another source is left alone. A weaker one (for example Resistance I) is replaced while the set is worn.
- Milk removes the bonus effects, but they come back within 0.5 seconds while the full set is still worn.
- The set bonus is removed when you log out or die. It returns on the next check after you log back in or respawn while wearing the set.
- In testing, a 20-damage mob attack against a player in the full set dealt about **0.86 damage** (19.0 HP → 18.14 HP).
- Each piece needs both its diamond armor base item and the `tastytreats:armor` custom data marker. A plain diamond piece with only `custom_model_data` looks like cheese armor but gives none of its stats and does not count for the set.
- The item tooltip shows the stats in the normal way (`+5 Armor`, `+4 Armor Toughness`, `+0.25 Knockback Resistance`). The lore shows the full set bonus and `The best armor in the world.`

## Crafting recipes

Every custom item has a crafting recipe. The recipes work in the 2×2 inventory grid and in a crafting table, and produce the genuine plugin items with their name, lore, model, food values, or armor stats.

| Result | Recipe type | Ingredients | Yield |
| --- | --- | --- | --- |
| **Block of Cheese** | Shaped 2×2 (`HH` / `HS`) | 3 Honeycomb + 1 Sugar | 1 |
| **Burger** | Shaped, vertical column (`B` / `M` / `B`) | 2 Bread + 1 Cooked Beef | 1 |
| **Orange Juice** | Shapeless | 1 Glass Bottle + 3 Glow Berries + 1 Sugar | 1 |
| **Grilled Cheese** | Shapeless | 1 Bread + 1 Block of Cheese | 2 |
| **Mozzarella Sticks** | Shapeless | 1 Block of Cheese + 1 Bread + 1 Egg | 4 |
| **Cheese Helmet** | Shapeless | 1 Diamond Helmet + 2 Block of Cheese | 1 |
| **Cheese Chestplate** | Shapeless | 1 Diamond Chestplate + 3 Block of Cheese | 1 |
| **Cheese Leggings** | Shapeless | 1 Diamond Leggings + 3 Block of Cheese | 1 |
| **Cheese Boots** | Shapeless | 1 Diamond Boots + 2 Block of Cheese | 1 |

- **Block of Cheese** is the base of the cheese recipes. Craft it first from honeycomb and sugar, or take it from the menu.
- For **Block of Cheese**, the three honeycomb and the sugar fill a 2×2 square, with the sugar in the bottom-right corner of that square (`HH` on top, `HS` below).
- For **Burger**, put the bread above and below the cooked beef in a vertical column.
- Wherever a recipe lists **Block of Cheese**, it accepts only a genuine Block of Cheese made by the plugin. A plain cookie or a different custom food cannot stand in for it. All other ingredients are normal vanilla items.
- Shaped recipes can sit anywhere in a crafting table grid.
- The recipe ids are `tastytreats:<item id>`: `block_of_cheese`, `burger`, `orange_juice`, `grilled_cheese`, `mozzarella_sticks`, `cheese_helmet`, `cheese_chestplate`, `cheese_leggings`, `cheese_boots`.
- The recipes are added when the plugin starts and removed when the plugin stops. On startup the plugin replaces any recipe that already uses one of its ids. If a recipe cannot be registered, the server log shows a warning.
- The resource pack is not needed to craft. It is needed only for the custom item models (and the menu frame).

## Menu GUI

Run **`/customfoods`** in game to open the Tasty Treats menu. `/customfoods menu`, `/customfoods gui`, and `/food` open it too.

![Tasty Treats menu mock-up](docs/gui_preview.png)

*This image is a generated mock-up of the menu, drawn from the same 16×16 tile art as the resource pack. It is not a screenshot from a Minecraft client.*

- The menu is a 54-slot chest with a gold title (`★ TASTY TREATS ★ | Menu`), a gold rind border, a dark cheese-board background, and two gold sparkle accents. The frame and background use custom tiles from the resource pack. Without the resource pack, those slots show paper.
- The five foods sit in the second row, in this order: Burger, Orange Juice, Grilled Cheese, Mozzarella Sticks, Block of Cheese. The four Cheese Armor pieces sit in the fourth row (slots 28, 30, 32, and 34), two rows below the foods: helmet, chestplate, leggings, boots. Two gold sparkle accents sit in the fourth column, one between the two groups of items and one below the armor row.
- Each item shows its normal name, lore, and stats, plus its crafting recipe (`Craft: ...`) and how to take it.
- **Food:** click or right-click to take a stack of **16**. **Shift-click** to take **1**.
- **Armor:** click to take **1** piece.
- The menu is read-only. You cannot move items into or out of its slots, and your own inventory is locked while the menu is open.
- Taking an item needs the `tastytreats.give` permission (OP by default). Without it, nothing is given and you see a red message.
- You get an action-bar message and a pickup sound when you take an item. Leftovers drop at your feet if your inventory is full.
- Opening the menu needs `tastytreats.command` (OP by default). The console cannot open the menu.

## Setup

Install both parts: the plugin adds the custom food and armor items and their effects, and the resource pack adds the custom models and worn armor texture.

Requirements:

- **Paper 26.2** (or a Paper fork) running **Java 25**. Paper is required: the plugin uses Paper's item component API and will not load on plain Spigot or Bukkit. Paper 26.2 requires Java 25.
- Minecraft Java Edition **26.2** clients.
- The item commands are OP-only by default. Grant the permissions below if you use a permissions plugin.

### 1. Install the plugin

1. Download **[TastyTreats-Plugin-26.2.jar](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-Plugin-26.2.jar)**.
2. Put it in your server's `plugins/` folder.
3. Restart the server. Check the console for: `TastyTreats enabled: 5 custom foods, Cheese Armor, crafting recipes, /customfoods menu, 3-minute effects, Paper 26.2.`

### 2. Install the resource pack

Pick one option.

**Option A — each player installs it (easiest):**

1. Download **[TastyTreats-ResourcePack-26.2.zip](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-ResourcePack-26.2.zip)**. Do not unzip it.
2. Put the ZIP in `.minecraft/resourcepacks/`.
3. In game, open **Options → Resource Packs**, enable **Tasty Treats**, and put it above any other pack that changes cookies or diamond armor.

**Option B — the server sends the pack to players:**

Add these two lines to `server.properties`:

```properties
resource-pack=https://raw.githubusercontent.com/waltersplayz-cloud/resourcepack/main/dist/TastyTreats-ResourcePack-26.2.zip
resource-pack-sha1=9de9944e6077124099d97ad5c358165d4aa71d28
```

Restart the server. Players get a resource pack prompt when they join. Add `require-resource-pack=true` only if you want to force the pack. If GitHub is slow or blocked for your players, upload the same ZIP to your own web host and change the URL.

### 3. Give foods and armor in game

```text
/customfoods
/customfoods give <player> <food> [amount]
/customfoods armor <player> [piece]
```

Examples:

```text
/customfoods
/customfoods give Steve burger 2
/customfoods give Steve mozzarella_sticks 3
/customfoods give Steve block_of_cheese 1
/customfoods armor Steve
/customfoods armor Steve helmet
```

- `/customfoods` (or `/customfoods menu` / `/customfoods gui`) opens the chest menu where you can take foods and armor with one click. See [Menu GUI](#menu-gui).
- Or craft the items with the [crafting recipes](#crafting-recipes).
- Foods: `burger`, `orange_juice`, `grilled_cheese`, `mozzarella_sticks`, `block_of_cheese`.
- Food amount: `1` to `64`. Larger amounts are split into stacks of 16. Leftovers drop at the player's feet if their inventory is full.
- Armor: leave out the piece (or use `set` / `all`) to give all four pieces. Use `helmet`, `chestplate`, `leggings`, or `boots` to give one piece. Full ids such as `cheese_helmet` also work.
- Hold right-click for 1.2–2.2 seconds to eat or drink a food. Right-click armor or drag it onto an armor slot to wear it.
- `/customfoods list` shows all five foods and every armor piece with its stats, and mentions the crafting recipes.
- Command aliases: `/food`, `/cfood`, and `/treats`.
- From the server console, leave out the leading `/`. The console can use `list`, `give`, and `armor`, but cannot open the menu.

## How the custom data works

### Foods

- The base item is **`minecraft:cookie`**.
- The resource pack overrides the cookie item definition with a `minecraft:select` on `minecraft:custom_model_data` (`strings[0]`):
  - `burger` → `foodpack:item/burger`
  - `orange_juice` → `foodpack:item/orange_juice`
  - `grilled_cheese` → `foodpack:item/grilled_cheese`
  - `mozzarella_sticks` → `foodpack:item/mozzarella_sticks`
  - `block_of_cheese` → `foodpack:item/block_of_cheese`
  - anything else → the normal vanilla cookie model (`minecraft:item/cookie`)
- So a normal cookie looks and works exactly like a vanilla cookie. Only a cookie with one of those custom model data strings gets a new look.
- The model select is visual only. Gameplay uses the strict custom data gate below, so a cookie with only `custom_model_data` stays a normal vanilla cookie to the plugin.
- The plugin builds each custom food with:
  - `minecraft:custom_model_data={strings:["burger"]}` (or the matching food id) for the model,
  - `minecraft:custom_data={PublicBukkitValues:{"tastytreats:food":"burger"}}` as the required marker (Paper's persistent data container),
  - a non-italic custom name and lore,
  - custom `minecraft:food`, `minecraft:consumable`, and `max_stack_size=16` components.
- When the plugin checks a cookie, it requires **both** `minecraft:cookie` and the `tastytreats:food` custom data marker. A cookie with only `custom_model_data` shows the custom model, but it has no plugin name or lore and gives no 3-minute effect.
- When a player finishes eating an item with the marker, the plugin applies the timed attribute modifiers and, for Grilled Cheese, Regeneration I.
- Player effects use transient attribute modifiers and are saved as a food id and end time in the player's persistent data. Extra current health from Burger, Mozzarella Sticks, or Block of Cheese is saved for the next login.

### Cheese Armor

- The base items are **`diamond_helmet`**, **`diamond_chestplate`**, **`diamond_leggings`**, and **`diamond_boots`**.
- The resource pack overrides each of those four item definitions with a `minecraft:select` on `minecraft:custom_model_data` (`strings[0]`):
  - `cheese_helmet` → `foodpack:item/cheese_helmet`
  - `cheese_chestplate` → `foodpack:item/cheese_chestplate`
  - `cheese_leggings` → `foodpack:item/cheese_leggings`
  - `cheese_boots` → `foodpack:item/cheese_boots`
  - anything else → the vanilla diamond armor model select, including all armor trims. Normal diamond armor, including trimmed diamond armor, keeps its normal look.
- For the worn look, each Cheese Armor piece sets the `minecraft:equippable` component's asset id to `foodpack:cheese`. The pack adds `assets/foodpack/equipment/cheese.json` with `humanoid` and `humanoid_leggings` layers. The textures are 64×32 files at `assets/foodpack/textures/entity/equipment/humanoid/cheese.png` and `assets/foodpack/textures/entity/equipment/humanoid_leggings/cheese.png`.
- The plugin builds each armor piece with:
  - `minecraft:custom_model_data={strings:["cheese_helmet"]}` (or the matching piece id),
  - `minecraft:custom_data={PublicBukkitValues:{"tastytreats:armor":"cheese_helmet"}}` as the required marker (Paper's persistent data container),
  - a non-italic custom name and lore,
  - `minecraft:attribute_modifiers` for armor, armor toughness, and knockback resistance. These replace the diamond armor's default modifiers.
  - `minecraft:enchantments` with the full enchantment list,
  - the `minecraft:unbreakable` component, and
  - the `foodpack:cheese` equippable asset id.
- When the plugin checks an armor item, it requires **both** the matching base item and the `tastytreats:armor` custom data marker. A diamond piece with only `custom_model_data` looks like cheese armor, but it has no plugin stats, no set credit, and no set bonus.
- The armor, toughness, and knockback resistance modifiers live on the items, so the game adds them while the piece is worn and removes them when it is taken off.
- The plugin checks the four armor slots every 0.5 seconds. When the helmet, chestplate, leggings, and boots slots all hold the matching genuine piece, it applies Resistance II and Fire Resistance with a 20-second duration and renews them when about 10 seconds remain. The plugin remembers which bonus effects it added and removes only those when the set breaks, so it does not strip stronger or longer potion effects from other sources.

### Crafting recipes

- The plugin registers nine normal Bukkit recipes at startup with the keys `tastytreats:burger`, `tastytreats:orange_juice`, `tastytreats:block_of_cheese`, `tastytreats:grilled_cheese`, `tastytreats:mozzarella_sticks`, `tastytreats:cheese_helmet`, `tastytreats:cheese_chestplate`, `tastytreats:cheese_leggings`, and `tastytreats:cheese_boots`. It removes them when the plugin disables.
- Each recipe result is built by the same food or armor service as `/customfoods give`, so a crafted item has the custom data marker, custom name, lore, model, and components. A crafted Grilled Cheese or Cheese Helmet works like a given one.
- Normal ingredients use a material choice (for example any bread). **Block of Cheese** uses an exact item choice built from the plugin's Block of Cheese, so the ingredient must be a genuine Block of Cheese with its `tastytreats:food=block_of_cheese` marker and model data. A plain cookie does not match.
- A recipe result is a normal base item stack (`cookie` for foods, `diamond_*` for armor) that already carries all of the custom data described above.

### Menu GUI

- The menu is a 54-slot chest inventory with a MiniMessage gradient title: bold `★ TASTY TREATS ★` in a gold gradient (`#FFE66D` → `#FFB52E` → `#FF8A1F`), a dark gray `|`, and `Menu` in cream (`#FFE9A8`).
- The border, background, and accent slots hold `minecraft:paper` items with `minecraft:item_model=foodpack:menu/<tile>` and `tooltip_display.hideTooltip=true`. The pack adds ten tiles (`border_tl`, `border_t`, `border_tr`, `border_l`, `border_r`, `border_bl`, `border_b`, `border_br`, `bg`, `accent`) under `assets/foodpack/items/menu/`, `assets/foodpack/models/item/menu/`, and `assets/foodpack/textures/item/menu/`. Each tile texture is 16×16 pixels.
- The food slots (11–15) and armor slots (28, 30, 32, 34) hold the real plugin items with extra lore lines: `Craft: <recipe>`, then `Click: ...` and `Shift-click: ...` hints.
- All clicks and drags are cancelled while the menu is open, so the menu is read-only. A click on a food button gives 16 of that food and a shift-click gives 1. A click on an armor button gives that piece. Every other slot, and every click in the player's own inventory, does nothing.
- Taking an item needs `tastytreats.give`. A player without it gets a red message and a villager "no" sound. Leftovers from a full inventory drop at the player's feet, and the action bar says how many dropped.

**Why is a plugin included?** A resource pack can only change how items look. It cannot make an item give effects, add custom lore, set armor stats or enchantments, or check a full set. The plugin supplies the edible behavior, stats, effects, names, and lore. You need both for the full experience.

## Commands and permissions

| Command | What it does |
| --- | --- | --- |
| `/customfoods`, `/customfoods menu`, `/customfoods gui` | Opens the Tasty Treats chest menu (players only). |
| `/customfoods give <player> <food> [amount]` | Gives custom food items to an online player. |
| `/customfoods armor <player> [piece]` | Gives the full Cheese Armor set, or one piece (`helmet`, `chestplate`, `leggings`, `boots`). |
| `/customfoods list` | Lists the five foods, the four armor pieces, their stats, the set bonus, and the crafting recipes hint. |
| `/food ...`, `/cfood ...`, `/treats ...` | Aliases for `/customfoods`. |

| Permission | Default | Allows |
| --- | --- | --- |
| `tastytreats.command` | OP | Use `/customfoods`, `/customfoods list`, and `/customfoods menu` / `/customfoods gui`, and open the Tasty Treats menu. |
| `tastytreats.give` | OP | Use `/customfoods give` and `/customfoods armor`, and take items from the menu. Includes `tastytreats.command`. |

## Verification

- Built and tested on **Paper 26.2 build 135** with **Java 25**.
- The Maven build's **5 unit tests** pass: food and armor ids and aliases, lore values, 3-minute durations, armor totals (30 armor, 20 toughness, 1.0 knockback resistance), enchantment lists, and the recipe keys/hints, menu slot layout, and title for every food and armor piece.
- A live-server test plugin ran **536 checks with 0 failures**: item components, names, lore, stack size, custom data round-trip after serialization, the strict custom data gate for foods and armor (custom model data alone is ignored), all food attribute values and replacement, 3-minute expiry, logout/restart restore, extra current health kept across logout, expired-login health clamping, death cleanup, external Regeneration preservation, offline timers, armor base items, armor attribute modifiers and slot groups, all enchantments, the unbreakable component, the `foodpack:cheese` worn asset, full-set detection (missing piece, vanilla piece, wrong piece, and visuals-only piece all rejected), the set bonus apply, keep, renew, expire, and removal cycle (including no re-application while plenty of time remains), external Resistance or Fire Resistance preservation, and logout cleanup. It also checks all nine recipes (keys, shape and ingredient lists, yields, exact Block of Cheese ingredient rejecting a plain cookie, a Burger, and Mozzarella Sticks while accepting a genuine block, results carrying the plugin marker, name, lore, model, food or armor components, and round-trip serialization), and the menu (54-slot chest, title text, tile models and hidden tooltips at every frame/background/accent slot, 45 tiles around 9 buttons, food and armor button slots, genuine button items, recipe and click lore).
- A real **26.2 player connection** (automated bot) ran **180 end-to-end checks with 0 failures** on a live Paper 26.2 server. It opened the menu with `/customfoods`, `/customfoods menu`, `/customfoods gui`, `/food`, and `/treats`; checked the window type (`minecraft:generic_9x6`), 90 slots, the title `★ TASTY TREATS ★ | Menu` with its gold gradient, all 54 filled top slots with the right `foodpack:menu/<tile>` models and hidden tooltips, and every food and armor button's name, marker, model, recipe line, and click hints; clicked the border (nothing), shift-clicked Orange Juice (exactly 1), clicked each food (16 each, with Burger right-clicked), clicked each armor piece (1 genuine piece each), and closed the menu. In the live 2×2 crafting grid it crafted three Blocks of Cheese (3 honeycomb + 1 sugar each), 2 Grilled Cheese from bread plus a crafted block (so the exact ingredient matched a crafted Block of Cheese), and a Cheese Helmet from a diamond helmet plus two crafted blocks; it confirmed the crafted items keep their marker, model, stats, enchants, unbreakable flag, food values, 16 stack size, and lore, confirmed the ingredients are used up, ate a crafted Grilled Cheese and saw `Grilled Cheese active for 3:00!`, and confirmed that bread plus a plain cookie gives no result. It also re-checked `/customfoods list`, `/customfoods give`, `/customfoods armor`, and a clean server log. Bot checks from version 1.1.0 (the food and armor code is unchanged) covered eating all five foods, logout/login restore with 24/28 HP kept, Regeneration healing, milk clearing effects, equipping all four armor pieces, **armor 30 / toughness 20 / knockback resistance 1.0**, **Resistance II and Fire Resistance**, a **20-damage mob attack reduced to 0.86 damage**, and removing the boots dropping the stats to 25 / 16 / 0.75 and removing the bonus effects. Two small paths in the menu handler were not exercised by the automated tests: the red permission message when a player lacks `tastytreats.give`, and the dropped-leftovers message when the inventory is full. They are verified by code review only.
- The resource pack was checked against the vanilla 26.2 client jar: item definition folder (`assets/minecraft/items/`), model folder, pack format 88, `minecraft:select` on `custom_model_data` for the cookie and the four diamond armor items, vanilla trim select preserved as the fallback, equipment asset (`assets/foodpack/equipment/cheese.json`), 32×32 RGBA item textures, 64×32 worn armor layers, and a 128×128 pack icon. The 10 menu tiles have item definitions (`assets/foodpack/items/menu/`), models, and 16×16 textures, and every JSON file in the ZIP is valid.
- The resource pack and the menu were **not** opened in a graphical Minecraft client, so the rendered item sprites, the worn cheese armor, the resource-pack prompt, and the in-game menu look were not viewed in a real client. The menu art is shown only as the generated mock-up in [Menu GUI](#menu-gui). The automated player was a Mineflayer bot, not a normal game client. If the models do not appear, make sure the pack is enabled in game and is above other packs that edit cookies or diamond armor. Whether the client lists the recipes in its recipe book was not checked.

## Troubleshooting

- **Foods look like normal cookies, or Cheese Armor looks like normal diamond armor:** Enable the resource pack. If another pack changes cookies or diamond armor, move Tasty Treats above it.
- **The resource pack shows as incompatible:** Check that the client is Minecraft Java **26.2**. This pack declares format `88` only. Minecraft 26.3 uses format 97.1 and needs an updated pack header.
- **`/customfoods` is unknown:** Check that the plugin JAR is in `plugins/` and the server log shows `TastyTreats enabled`. Make sure you are on Paper 26.2 with Java 25.
- **Food shows the right model but has no lore or special effect:** Use `/customfoods give ...`. The resource pack only changes the model when `custom_model_data` matches. The plugin only treats a cookie as a custom food when the item has its `tastytreats:food` custom data marker, which `/customfoods give` adds. A cookie with only `custom_model_data` stays a normal vanilla cookie and gives no effect.
- **Cheese Armor shows the cheese model but has no extra stats or set bonus:** Use `/customfoods armor ...`. A diamond armor item with only `custom_model_data` is still a normal diamond piece to the plugin. Its stats and set bonus need the `tastytreats:armor` custom data marker that the command adds.
- **The full set bonus is missing:** Wear all four genuine pieces: Cheese Helmet, Cheese Chestplate, Cheese Leggings, and Cheese Boots. Wait 0.5 seconds. If another source is giving you a stronger Resistance or a longer Fire Resistance, the plugin keeps that effect instead of replacing it.
- **Effect disappeared:** You died, drank milk, took off part of the armor set, or 3 minutes passed. Re-eat the food to start a new 3:00 timer. Re-equip the full armor set to get the set bonus back within 0.5 seconds.
- **Menu frame shows plain paper:** Enable the resource pack. The border and background are drawn by the pack's `foodpack:menu/*` item models. The food and armor buttons work without the pack.
- **Menu says you do not have permission:** Give the player `tastytreats.give` to take items from the menu. Opening the menu needs `tastytreats.command`.
- **A recipe does not accept a cookie as cheese, or a recipe is missing:** Block of Cheese in the recipes must be a genuine plugin Block of Cheese. Craft it from 3 honeycomb and 1 sugar, or take it from the menu. The recipes are added when the plugin starts, so check the server log for the `TastyTreats enabled` line and for recipe warnings.

## Repository layout

```text
resourcepack/                     Source resource pack (pack.mcmeta, pack.png, assets/)
plugin/                           Maven project for the Paper 26.2 plugin
tools/generate_art.py             Regenerates the 32×32 item sprites, 16×16 menu tiles, worn armor layers, equipment asset, pack icon, and preview images
tools/fonts/                      Fonts used for the preview images (SIL OFL, licenses included)
docs/preview.png                  Preview image used in this README
docs/gui_preview.png              Generated mock-up of the /customfoods menu (not a game screenshot)
dist/TastyTreats-ResourcePack-26.2.zip   Ready-to-use resource pack
dist/TastyTreats-Plugin-26.2.jar         Ready-to-use plugin
```

### Build from source

Use Java 25 and Maven 3.9+:

```bash
mvn -f plugin/pom.xml clean package
```

The plugin JAR is written to `plugin/target/TastyTreats-1.2.0.jar`. The Maven build also runs the unit tests.

To rebuild the item textures, menu tiles, worn armor layers, equipment asset, pack icon, and preview images:

```bash
python3 -m venv .venv
.venv/bin/pip install pillow
.venv/bin/python tools/generate_art.py
```

To rebuild the downloadable ZIP after changing the pack:

```bash
(cd resourcepack && zip -q -r -X ../dist/TastyTreats-ResourcePack-26.2.zip pack.mcmeta pack.png assets)
```
