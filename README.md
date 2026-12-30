# Tasty Treats — Minecraft Java 26.2 (Paper)

Custom foods, an **Oven and Frying Pan cooking system**, and the best armor set for a **Paper 26.2** server: **19 foods**, **Cheese Armor** (helmet, chestplate, leggings, boots), and a placeable Block of Cheese. The five classic foods are **Burger**, **Orange Juice**, **Grilled Cheese**, **Mozzarella Sticks**, and **Block of Cheese**. The other 14 foods are dishes you cook in the Oven: Fried Egg, Bacon, Cheesy Omelette, Breakfast Plate, Pancakes, Chorus Crepe, Donut, Fish and Chips, Seared Salmon, Steak Dinner, Chicken Nuggets, Veggie Stir-Fry, Loaded Fries, and the Gourmet Meal. The cooking textures and 3D cookware models come from the attached **SonionCooking** pack: 16×16 sprites for the Burger and the 14 cooked dishes, and a full-block Oven and Frying Pan. The other classic foods and Cheese Armor keep their 32×32 pixel-art textures. Each food has its own item model, a proper item name, tooltip lore, and a 3-minute effect. **Block of Cheese is placeable:** place it like cake, then eat it one slice at a time (7 slices), with a 3D cheese block model that gets smaller with every slice. Cheese Armor has four item sprites, a custom worn cheese texture, maximum armor stats, and a full-set bonus.

**Craft an Oven and a Frying Pan**, place the Oven (SonionCooking 3D model), set the Frying Pan on top (SonionCooking 3D model), and right-click the Oven to open the **warm brown, orange and cream, furnace-shaped cooking menu** and its Recipe Book. Put ingredients in the four slots and cook a dish; the oven keeps cooking while the menu is closed. See [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking).

Every classic food, every armor piece, the Oven, and the Frying Pan have a **crafting recipe** (11 in total); the 14 oven dishes are cooked, not crafted. **`/customfoods` opens a custom chest menu** with all 19 foods, the Oven and the Pan, their recipes, and one-click giving.

The same resource pack and TAB config also give the server a **Sonion MC** look for the TAB sidebar, tab list, header/footer and HUD: a logo-banner sidebar with custom icons, a themed tab list, header and footer, and a purple/pink hotbar and crosshair HUD. The inventory and menu screens use a separate **warm brown, orange and cream cooking UI** like the reference screenshots: a dark chocolate panel and frame, parchment pages, parchment pages whose item buttons sit on the same page tile, orange-rimmed dark slots with a matching slot tile, a gold-ring result slot, and a cream player inventory. See [Sonion MC sidebar, tab list and hotbar](#sonion-mc-sidebar-tab-list-and-hotbar) and [Inventory GUIs (survival, creative and chest windows)](#inventory-guis-survival-creative-and-chest-windows). The pack also adds **12 rank badges** for your LuckPerms groups (media, manager, owner, co_owner, developer, head_developer, head_admin, admin, helper, head_builder, builder and default → MEMBER) in the tab list and above player heads. See [Rank badges for LuckPerms groups](#rank-badges-for-luckperms-groups).

![Tasty Treats preview](docs/preview.png)

## Download

> **You need BOTH files for the full experience.** The resource pack draws the 19 foods, the SonionCooking placed Oven and Frying Pan 3D models, the placed cheese block in its 7 bite stages, the four Cheese Armor pieces (including the worn armor texture), the warm brown, orange and cream menu tiles (dark and parchment frames, matching item-slot backgrounds, flame stages, progress arrows and the result ring), the themed chest and inventory windows, and the 12 rank badges. It also adds the Sonion MC sidebar font, the purple/pink hotbar/crosshair HUD sprites and the restyled survival and creative inventory textures. The Paper 26.2 plugin makes them custom foods, runs the Oven and Frying Pan cooking, the placeable cake-like cheese block, the armor with names, lore, 3-minute effects, armor stats, and the set bonus. The plugin uses the Paper API and does **not** run on plain Spigot or Bukkit.

| File | Direct download | SHA-1 |
| --- | --- | --- |
| Resource pack (ZIP) | **[Download TastyTreats-ResourcePack-26.2.zip](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-ResourcePack-26.2.zip)** | `d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66` |
| Paper plugin (JAR) | **[Download TastyTreats-Plugin-26.2.jar](https://github.com/waltersplayz-cloud/resourcepack/raw/main/dist/TastyTreats-Plugin-26.2.jar)** | `d5dbf449b37859184724ec817923967488cf639d` |

These links open the file directly, so the browser downloads it. You can also open the [repository home page](https://github.com/waltersplayz-cloud/resourcepack) and use the files in [`dist/`](dist/).

- Resource pack package format: **88** (Minecraft Java **26.2** only)
- Plugin API version: **26.2** (Paper 26.2, Java 25), plugin version **1.6.0**
- TAB files: [`tab/config.yml`](tab/config.yml) (TAB config, config-version 7; goes to `plugins/TAB/config.yml`) and [`tab/groups.yml`](tab/groups.yml) (rank badges and names for all 12 LuckPerms groups; goes to `plugins/TAB/groups.yml`)

## Rank badges for LuckPerms groups

![Rank badges mock-up](docs/rank_badges_preview.png)

*Generated mock-up of the 12 rank badge glyphs, a nametag and a tab list sample. It uses the real badge textures from the pack; the player names are sample text. It is not a game screenshot.*

The combined pack adds the `ranks:ui` font with one rounded rank badge for each of your 12 LuckPerms groups. `tab/groups.yml` gives each group its badge in the tab list and above the player's head (nametag), like your screenshot: **badge + one space + player name**. The `default` group and any unknown group show **MEMBER**.

| Group | Badge | Glyph | Badge color | Badge texture |
| --- | --- | --- | --- | --- |
| `media` | MEDIA | `U+E100` | `#E8307F` pink | `media.png` |
| `manager` | MANAGER | `U+E101` | `#7A3FD1` violet | `manager.png` |
| `owner` | OWNER | `U+E102` | `#C62828` red | `owner.png` |
| `co_owner` | CO-OWNER | `U+E103` | `#E06A1F` orange | `co_owner.png` |
| `developer` | DEVELOPER | `U+E104` | `#2F8FE8` sky blue | `developer.png` |
| `head_developer` | HEAD DEVELOPER | `U+E105` | `#1D4FB8` royal blue | `head_developer.png` |
| `head_admin` | HEAD ADMIN | `U+E106` | `#9B2FD6` purple | `head_admin.png` |
| `admin` | ADMIN | `U+E107` | `#C2388F` magenta | `admin.png` |
| `helper` | HELPER | `U+E108` | `#17A398` teal | `helper.png` |
| `head_builder` | HEAD BUILDER | `U+E109` | `#1E7A46` forest green | `head_builder.png` |
| `builder` | BUILDER | `U+E10A` | `#43A047` green | `builder.png` |
| `default` | MEMBER | `U+E10B` | `#80848C` gray | `member.png` |

The 12 glyphs live in `resourcepack/assets/ranks/font/ui.json` and `resourcepack/assets/ranks/textures/font/`. Each badge is a 9 px tall bitmap glyph with `ascent: 8`: in a text line at y it draws from y−1 to y+8, so it fits the 9 px tab-list row and sits inside the 10 px nametag background box (y−1 to y+9) with 1 px to spare. Its advance is texture width + 1 px. Widths run from 41 px (MEDIA, OWNER) to 95 px (HEAD DEVELOPER). The badge text uses white 5×7 pixel letters inside a rounded 9 px pill with a 1 px dark outline and lighter top / darker bottom edge shading. `tab/groups.yml` has one section per rank; each sets `tabprefix` and `tagprefix` to `<font:ranks:ui>GLYPH</font> ` (the glyph from the table plus one space), inheriting `customtabname: "%player%"`, `tabsuffix: ""` and `tagsuffix: "%luckperms-suffix%"` from `_DEFAULT_`.

### Setup for the rank badges

1. Install the new resource pack ZIP (same link as above, SHA-1 `d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66`). Replace the old ZIP and press **F3+T** in game.
2. Copy [`tab/groups.yml`](tab/groups.yml) to `plugins/TAB/groups.yml` and [`tab/config.yml`](tab/config.yml) to `plugins/TAB/config.yml`, then run `/tab reload`. `tab/config.yml` sorts players in the rank order above (`GROUPS:media,manager,owner,...`) and lists the same 12 ranks in `primary-group-finding-list`.
3. Make sure each player has one of the 12 groups as their LuckPerms primary group, for example `/lp user Steve parent set builder`. TAB reads the primary group from LuckPerms; players in `default` (or any group not in the list) show MEMBER.
4. Optional: run the LuckPerms prefix commands below for chat.

### LuckPerms prefix commands (optional, for chat)

The tab list and nametags get their badge from `tab/groups.yml`, not from `%luckperms-prefix%`, so you do not need these commands for badges. They set each group's LuckPerms prefix to a bold colored label that matches its badge. Use them if your chat plugin shows `%luckperms-prefix%` and you want chat to match. Run them from the server console without the leading `/`.

```text
/lp group media meta setprefix 100 "&#E8307F&lMEDIA &r"
/lp group manager meta setprefix 100 "&#7A3FD1&lMANAGER &r"
/lp group owner meta setprefix 100 "&#C62828&lOWNER &r"
/lp group co_owner meta setprefix 100 "&#E06A1F&lCO-OWNER &r"
/lp group developer meta setprefix 100 "&#2F8FE8&lDEVELOPER &r"
/lp group head_developer meta setprefix 100 "&#1D4FB8&lHEAD DEVELOPER &r"
/lp group head_admin meta setprefix 100 "&#9B2FD6&lHEAD ADMIN &r"
/lp group admin meta setprefix 100 "&#C2388F&lADMIN &r"
/lp group helper meta setprefix 100 "&#17A398&lHELPER &r"
/lp group head_builder meta setprefix 100 "&#1E7A46&lHEAD BUILDER &r"
/lp group builder meta setprefix 100 "&#43A047&lBUILDER &r"
/lp group default meta setprefix 100 "&#80848C&lMEMBER &r"
```

- If a rank already has an old prefix at a different priority, remove it with `/lp group <rank> meta removeprefix <priority> <old text>` so chat shows one prefix.
- Check a group with `/lp group owner info`; the `Prefix:` line should show the new label. The bold hex colors are stored by LuckPerms and shown in chat, not in the plain console output.
- The badge in the tab list and nametag does not change if you edit LuckPerms prefixes later. To change badge text or colors, edit `RANK_BADGES` in `tools/generate_art.py` and rebuild the pack.

## Sonion MC sidebar, tab list and hotbar

This section adds the custom **Sonion MC** look to your TAB list and HUD, in the same purple/pink palette as your header. The pack carries the `sonion:ui` font (a 128×28 logo banner, a 133×145 decorated sidebar panel, a divider, 12 row icons and three float spacers) and themed hotbar and crosshair HUD sprites. The inventory and menu windows use a separate **warm brown, orange and cream cooking UI** that matches your Recipe Book and Oven reference screenshots (see [Inventory GUIs (survival, creative and chest windows)](#inventory-guis-survival-creative-and-chest-windows)). `tab/config.yml` is a drop-in replacement for your TAB config with the same keys and `config-version: 7`; `tab/groups.yml` is a drop-in for `plugins/TAB/groups.yml` and gives each of the 12 LuckPerms ranks its badge from the `ranks:ui` font, then the player name (see [Rank badges for LuckPerms groups](#rank-badges-for-luckperms-groups)).

![Sonion MC sidebar mock-up](docs/sonion_scoreboard_preview.png)

*Mock-up of the TAB sidebar drawn with the pack's real glyphs, including the decorated background panel. It is not a screenshot.*

![Sonion MC tab list mock-up](docs/sonion_tablist_preview.png)

*Mock-up of the tab list (player list): header with logo, welcome line and online counts; player names with rank badges and ping values; footer with balance, ping, world, time and memory. It uses the pack's real logo and icons; the player heads are mock art. It is not a screenshot.*

![Sonion MC hotbar mock-up](docs/sonion_hotbar_preview.png)

*Mock-up of the hotbar HUD drawn with the pack's real HUD sprites and the 9 Tasty Treats item sprites. It is not a screenshot.*

![Sonion MC inventory mock-up](docs/sonion_inventory_preview.png)

*Mock-up of the survival inventory (left), the creative item tab (middle) and the creative "Survival Inventory" tab (right), drawn with the pack's warm cream, chocolate and orange GUI textures and the 9 Tasty Treats item sprites. Labels use the preview font (VT323 instead of Minecraft's font) and the figure in the preview windows is mock art, not a player skin. It is not a screenshot.*

![Sonion MC crosshair attack indicator mock-up](docs/sonion_crosshair_preview.png)

*Mock-up of the crosshair attack indicator (the 26.2 default) on six scenes: day sky, cloud, grass, dusk, night and nether. It uses the pack's real sprites and the client's invert blend. It is not a screenshot.*

### What changed in the TAB config

| Part | New look |
| --- | --- |
| Sidebar (`scoreboard-1.20.3+`) | 15 lines: a decorated 133×145 panel drawn behind the text by the title glyph (1 px ink outline, purple-to-pink gradient rim, translucent dark fill, header rule, sparkle ornament and gold corner studs); logo banner as the title (covered by the two empty lines under it), date + time row, player row, 7 stat rows (`RANK`, `GROUP`, `BALANCE`, `ONLINE`, `STAFF`, `WORLD`, `PING`) with a colored bar + icon and right-aligned colored values (padded 4 px off the frame by the trailing spacer glyph), a gradient divider, a `Thanks for playing!` footer and one empty padding line. |
| Tab header | Divider, logo banner, `Welcome back, <player>!`, and one line with the online and staff counts and their icons. |
| Tab footer | Divider, balance + ping line, world + time line, memory line, divider. |
| Tab list names | Rank badge from the `ranks:ui` font (`<font:ranks:ui>GLYPH</font> `) + `%player%`. These come from `tab/groups.yml` → `plugins/TAB/groups.yml` (`tabprefix`, `customtabname`, `tabsuffix`), not from `tab/config.yml`. The same badge is used in nametags (`tagprefix`). The sidebar GROUP row still shows `%group%`. |
| Player list ping column | Gradient `PING` label (shown on Bedrock only); each player's value is bold cyan `%ping%ms` (1.20.3+ `fancy-value`, the only part Java players see, so the tab list preview shows only the values). |
| Belowname | `<coin> %ds_balance% • <trophy> %rankup_rank%` per player, followed by a static gold star title. |
| Vanished marker | `<#9D8EC7>» Vanished`. |

- Only visual values changed, with one exception: the ignored `tablist-name-formatting.format` key was removed (see the bullet below). Every other setting from your config is kept, including `mysql`, `proxy-support`, `layout`, `conditions`, `placeholder-refresh-intervals`, `primary-group-finding-list`, `display-condition` and `config-version: 7`.
- Placeholders used are only TAB built-ins and ones your config already used (the tab list and nametags no longer use `%luckperms-prefix%`; they use the rank badge): `%date%` and `%time%` are TAB built-ins (your config already sets their formats; now they are also shown), `%luckperms-suffix%` is the TAB placeholder for the player's LuckPerms suffix (used in `tagsuffix`; no expansion needed), and the rest were already in your lines: `%player%`, `%online%`, `%staffonline%`, `%rankup_rank%`, `%group%`, `%ds_balance%`, `%world%`, `%ping%`, `%memory-used%`, `%memory-max%`. No new plugins or expansions are needed. If `%ds_balance%` showed `$inf` before, it still needs the same placeholder expansion check as before (for example `/papi parse me %ds_balance%`).
- `placeholders.time-format` is now `"HH:mm"` (for example `14:32`) and `placeholders.date-format` is `"dd/MM/yyyy"` (for example `29/12/2026`), so the sidebar row stays compact. Change them back if you want the old formats.
- Right-aligned stat values use the 1.20.3+ `||` number format, which matches your existing `%player-version-id%>=765;%bedrock%=false` display condition. With normal sample values every text row (including the 4 px value spacer) measures 119 px or less, the divider advances 128 px, and the title stays as wide as the 129 px logo, so the sidebar keeps the 129 px width.
- The belowname title is now a static star icon. The client shows one belowname title for all players, so TAB warns if a per-player placeholder is in the title; `%ds_balance%` and `%rankup_rank%` are both in `fancy-value`, which is resolved per player.
- **Tab list names live in `tab/groups.yml`, not in `tab/config.yml`.** TAB 6.2 and 6.3 read tab list names only from `plugins/TAB/groups.yml` (`tabprefix`, `customtabname`, `tabsuffix`). The `format` key that older TAB guides show under `tablist-name-formatting` is ignored (TAB logs `unknown key "format"`), so it was removed from `tab/config.yml`. `tab/groups.yml` puts `customtabname: "%player%"`, `tabsuffix: ""` and `tagsuffix: "%luckperms-suffix%"` in `_DEFAULT_`, and gives each of the 12 rank sections its `tabprefix` and `tagprefix` badge (`<font:ranks:ui>GLYPH</font> `).
- Change any color, label or icon in `tab/config.yml` freely, but keep the title string `<font:sonion:ui>\uE002\uE01C\uE003\uE000</font>`, the two empty lines under it, the empty last line and the trailing `<font:sonion:ui>\uE004</font>` spacer on each right-aligned value (without it the value ends on the frame): the decorated panel glyph fits the shipped 15-line sidebar. The glyphs are listed below.

### Sonion font glyphs (`sonion:ui`)

| Glyph | Character | Size | Used for |
| --- | --- | --- | --- |
| Logo banner | `\uE000` | 128×28 | Sidebar title, tab header |
| Divider | `\uE001` | 128×7 | Sidebar divider |
| Player | `\uE010` | 13×9 | Sidebar player row |
| Trophy (rank) | `\uE011` | 13×9 | RANK row, belowname |
| Shield (group) | `\uE012` | 13×9 | GROUP row |
| Coins (balance) | `\uE013` | 13×9 | BALANCE row, tab footer, belowname |
| Globe (online) | `\uE014` | 13×9 | ONLINE row, tab header |
| Crown (staff) | `\uE015` | 13×9 | STAFF row, tab header |
| Grass block (world) | `\uE016` | 13×9 | WORLD row, tab footer |
| Signal bars (ping) | `\uE017` | 13×9 | PING row, tab footer |
| Calendar | `\uE018` | 13×9 | Sidebar date row |
| Clock | `\uE019` | 13×9 | Tab footer time |
| Star | `\uE01A` | 13×9 | Belowname title |
| Heart | `\uE01B` | 13×9 | Sidebar footer |
| Sidebar panel | `\uE01C` | 133×145 | Decorated panel behind the sidebar text (drawn by the sidebar title) |
| Space, 2 px left | `\uE002` | -2 px advance | Sidebar title: starts the panel 2 px left of the text x |
| Space, 132 px back | `\uE003` | -132 px advance | Sidebar title: returns to the text x for the logo |
| Value spacer | `\uE004` | +4 px advance | End of each right-aligned sidebar value: moves the value 4 px off the frame |

Each 13×9 icon cell has a 2 px colored bar, a gap and a 9×9 icon, like the colored bars in your FLORA reference. In the config they are written as YAML escapes such as `"<font:sonion:ui>\uE011</font>"`. The font is defined in `resourcepack/assets/sonion/font/ui.json` and uses textures under `resourcepack/assets/sonion/textures/font/`. The three spaces are float advances in a `space` provider (26.2 reads `advances` with `Codec.FLOAT`, so negative values load).

### Hotbar and crosshair HUD sprites

The pack overrides these vanilla 26.2 sprites under `assets/minecraft/textures/gui/sprites/hud/`:

| Sprite | Size | New look |
| --- | --- | --- |
| `hotbar.png` | 182×22 | 9 dark purple slots in a purple-to-pink gradient frame with gold rivets between slots; slot cells and item positions match vanilla pixel for pixel. |
| `hotbar_selection.png` | 24×23 | Gold and purple/pink glowing frame with white corner gems and a white jewel on top; the 16×16 item window stays transparent. |
| `hotbar_offhand_left.png`, `hotbar_offhand_right.png` | 29×24 | Matching gold and gradient offhand frames. |
| `experience_bar_background.png` | 182×5 | Dark purple track. |
| `experience_bar_progress.png` | 182×5 | Purple-to-pink gradient fill. |
| `hotbar_attack_indicator_background.png` | 18×18 | Dark purple sword outline. |
| `hotbar_attack_indicator_progress.png` | 18×18 | Gold-to-pink sword fill. |
| `crosshair_attack_indicator_background.png` | 16×4 | Opaque dark purple silhouette of the small sword that sits under the crosshair. |
| `crosshair_attack_indicator_progress.png` | 16×4 | Mid-tone gold hilt and guard, a purple-to-pink blade edge and a pale near-white core; the sword fills from the hilt as the attack charges. |
| `crosshair_attack_indicator_full.png` | 16×16 | The same sword with a bright tip and a pale pink plus below it when the attack is fully charged. |

Minecraft 26.2 sets **Attack Indicator** to **Crosshair** by default, so most players see the crosshair mini-sword. Both the Hotbar and Crosshair attack indicator settings are themed.

The client draws these three sprites with the same **invert blend** as the crosshair: `result = sprite + scene − 2 × sprite × scene` for each color channel. So the sword's colors on screen change with the background, like the crosshair itself:

| Background | Sword on screen |
| --- | --- |
| Night, caves (dark scenes) | Gold-tan hilt, orchid-to-pink blade with a pale core, pale pink plus. |
| Grass, leaves, dirt | Muted tan hilt with a lavender-violet blade. |
| Nether, dark red scenes | Violet blade with a pale cyan core and a pale blue plus. |
| Dusk, purple skies | Muted rose and sage tones, close to the pale green inverted crosshair. |
| Day sky, water | Olive-gold to amber blade with a slate hilt, matching the orange inverted crosshair. |
| White clouds or snow | Dark blade with a green top edge, slate hilt and a dark plus. |
| Mid-gray stone | Faint gray, like the vanilla indicator. |

The raw PNG colors are chosen for this blend. If you edit these three PNGs, test them on dark, bright and mid-gray backgrounds, not only in an image viewer.

### Inventory GUIs (survival, creative and chest windows)

The pack gives the survival inventory, the creative inventory tabs and the generic chest windows the same warm brown, orange and cream look as your Recipe Book and Oven reference screenshots: a 1 px deep-chocolate outline (`#241007`), a 2 px orange/amber bevel frame, a warm cream panel, dark chocolate slots (a mottled `#33180B`–`#3B1B0E` window, typically `#36190C`, inner luminance 23–48 of 255) with burnt-orange rims (`#48200A` outer cell rim; `#F3A13A`, `#DC7C20` and `#8A3E10` trim), and the 9-slot hotbar row inside a rounded dark tray with gold studs. The panel stays light because the client draws the container labels ("Crafting" and the creative tab titles) in dark gray `#404040` without a shadow. The purple/pink Sonion HUD hotbar and crosshair above stay unchanged.

| Texture (under `assets/minecraft/textures/gui/`) | Size | New look |
| --- | --- | --- |
| `container/generic_54.png` | 256×256 (176 wide; used slices 0..125 and 126..221) | Generic chest windows used by `/customfoods`, the Oven menu, the Recipe Book and vanilla chests. For the top, the client draws rows 0..rows×18+16: a dark chocolate panel with an orange rim and 18×18 orange-bordered dark cells. Below it, from source row 126, it draws the 96 px cream player inventory: the dark-gray `Inventory` label on a light cream strip, 3×9 dark slots, and a framed hotbar tray with 9 dark slots. |
| `container/inventory.png` | 256×256 (176×166 used) | Survival inventory: armor, offhand, 2×2 crafting, result, 3×9 and hotbar slots restyled as dark chocolate slots with orange rims; deep-chocolate framed preview window on the vanilla player box (26..74, 8..77); orange-to-gold crafting arrow at (135, 29); amber divider with a gold jewel; dark hotbar tray. |
| `container/creative_inventory/tab_items.png` | 256×256 (195×136 used) | Creative item tabs (5×9 grid + hotbar row): cream panel, dark chocolate slots, dark framed scrollbar track at x 174..187, amber divider with a gold jewel, hotbar tray. The tab title at (8, 6) stays readable on the cream panel. |
| `container/creative_inventory/tab_inventory.png` | 256×256 (195×136 used) | Creative "Survival Inventory" tab (41 slots): dark framed preview window (73..104, 6..48), the 5 armor/offhand slots around it, a 3×9 grid at y 53/71/89, hotbar tray, and the destroy-item (X) slot at (172, 111) in warm red-orange with a cream X. The client hides the title on this tab, and this tab has no scrollbar. |
| `container/creative_inventory/tab_item_search.png` | 256×256 (195×136 used) | Same as `tab_items.png` plus the sunken dark chocolate search field at (80, 4)..(169, 15), so the white search text stays readable. |
| `sprites/container/creative_inventory/tab_top_selected_1..7.png`, `tab_top_unselected_1..7.png`, `tab_bottom_selected_1..7.png`, `tab_bottom_unselected_1..7.png` | 26×32 | Top and bottom creative tabs. Unselected tabs are dark chocolate with an orange rim; the selected tab is cream with a gold crest and orange trim and opens into the panel. The pixel masks are identical to vanilla, so the selected/unselected and first/last tab joins work as in vanilla. |
| `sprites/container/creative_inventory/scroller.png`, `scroller_disabled.png` | 12×15 | Dark chocolate scrollbar grip with orange trim and three gold grip lines, and a muted brown disabled version. |
| `sprites/container/slot/helmet.png`, `chestplate.png`, `leggings.png`, `boots.png`, `shield.png` | 16×16 | Empty-slot placeholder icons recoloured from dark gray to warm light tan (`#E4BC86`) so they stay visible on the dark slots. Same pixel masks as vanilla. |

- Item positions are unchanged: every slot keeps vanilla's 18×18 cell and 16×16 item window (items sit at cell + 1, + 1), so item icons, stack counts, the hover highlight and tooltips line up as in vanilla. All four sheets keep the vanilla 256×256 size, and the same opaque pixel outline as the vanilla texture in the blitted region.
- **Item backgrounds match the UI.** Blank page slots show the `page_bg` tile. Food, armor, cookware, arrow and Recipe Book dish buttons use two-layer item models (`foodpack:page/<id>`) whose layer 0 is the same `page_bg` tile and layer 1 is the icon, so each item cell matches the parchment page. In the Oven menu (`CookMenu`), the dark ingredient slots keep the `generic_54.png` 16×16 window (`#33180B`–`#3B1B0E`, typically `#36190C`, the exact pixels of the `slot` tile); a real ingredient or finished dish sits on that same dark window, and a ready dish uses the two-layer `foodpack:result/<id>` model (dish layer 0, ring overlay layer 1) so the gold `result` ring stays around it. Taking the dish out gives a fresh plain dish item without the ring. The panel `bg` tile is the slightly lighter chocolate brown around the slots. There is no gray tile or purple panel behind items.
- Only the survival inventory (opened with E), the creative inventory tabs and generic chest windows change. Furnaces, the crafting table, other containers and the vanilla recipe book stay vanilla, and no slot moves.
- The item icons, the creative tab icons and the tab hover tooltip are drawn by the client on top of these textures and stay unchanged. The HUD hotbar and crosshair sprites (purple/pink, section above) are separate from these container textures.

### Install the Sonion UI

1. Download the resource pack from the download above (same file name, new SHA-1 `d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66`). Replace the old ZIP, enable it in game, put it above other packs that change the hotbar, fonts or `assets/minecraft/textures/gui/`, and press **F3+T** if the game still shows the old textures or icons.
2. Stop the server (or be ready to run `/tab reload`), then copy **both** TAB files. Keep backups of your old files:
   - [`tab/config.yml`](tab/config.yml) → `plugins/TAB/config.yml` (sidebar, header, footer, belowname, player list ping column).
   - [`tab/groups.yml`](tab/groups.yml) → `plugins/TAB/groups.yml` (rank badge + player name in the tab list and nametags for all 12 ranks). TAB generates its own `plugins/TAB/groups.yml` on first start; there is no `groups-snippet.yml` in `plugins/TAB/`.
3. Start the server or run `/tab reload`. Look for `[TAB] Enabled` (and `[TAB] Successfully reloaded` after `/tab reload`) in the console. If TAB converts config version 7 to 8 on 6.3.x, that is expected.
4. `tab/groups.yml` already has sections for all 12 ranks from your list (`media`, `manager`, `owner`, `co_owner`, `developer`, `head_developer`, `head_admin`, `admin`, `helper`, `head_builder`, `builder` and `default`). If you add another group, add a section with the same keys; groups not listed fall back to `_DEFAULT_` (plain `%player%` name, no badge).
5. Each rank's badge comes from its section in `tab/groups.yml`, so no LuckPerms prefix is needed for the tab list or nametag. Set each player's primary group with `/lp user <name> parent set <rank>` and check it with `/lp user <name> info`. To make chat prefixes match the badges, run the optional commands in [LuckPerms prefix commands](#luckperms-prefix-commands-optional-for-chat).

- **The resource pack is required** for the logo, icons, divider, sidebar panel, the custom hotbar and the inventory redesign. Without it, the private-use glyphs show as empty boxes in the sidebar, header/footer and tab list, and the hotbar and inventories stay vanilla. Foods, armor, the menu and placed cheese work without it as before.
- **Both TAB files are needed for the full look.** `tab/config.yml` alone gives the sidebar, header, footer, belowname and ping column. Without `tab/groups.yml` in `plugins/TAB/groups.yml`, the tab list keeps the default look (or your old `groups.yml` values).
- The Sonion glyphs use the Unicode private use area (`U+E000`–`U+E01C`) and the custom font `sonion:ui`; the rank badges use `U+E100`–`U+E10B` and the custom font `ranks:ui`. They only render inside `<font:sonion:ui>…</font>` or `<font:ranks:ui>…</font>` with the pack enabled. Normal chat, signs and anvils do not use them.
- The HUD sprites apply to every world that uses the pack: new hotbar, selection frame, offhand frames, XP bar and attack indicator (both the Hotbar setting and the default Crosshair setting). Hearts, hunger, armor, air bubbles and the crosshair itself stay vanilla. The inventory textures apply to the survival inventory and the creative inventory screens.
- **Players without the resource pack see empty boxes** where the logo and icons are. The scoreboard is skipped for Bedrock players by your `%bedrock%=false` condition, but the header, footer, tab list name, player list ping label and belowname still contain the icon glyphs for every player, and Bedrock clients do not load the Java pack. If you want clean text there for packless or Bedrock players, remove the `<font:sonion:ui>…</font>` icon tags in those places.
- **Decorated sidebar panel:** in 26.2 the client still draws the sidebar box itself as plain translucent black (title strip 40%, body 30%), and there is no vanilla sprite to restyle it. The pack paints its own 133×145 panel over that box instead. The sidebar title is `<font:sonion:ui>\uE002\uE01C\uE003\uE000</font>`: a -2 px space, the panel glyph (advance 134 px), a -132 px space and the 128×28 logo (advance 129 px). The title still measures 129 px, so the client keeps the sidebar 129 px wide and places the title at the text x; the panel glyph then starts at content x -2 and covers the box from 1 px above the title text line down to the last box row of 15 lines, and the client draws the logo and all 15 lines over it. The panel is a glyph, so it renders in its own texture colors. The title relies on left-to-right glyph order: on a client set to an RTL language (for example Arabic or Hebrew) the game reorders the title glyphs and the panel will not line up.
- Each right-aligned value ends with `<font:sonion:ui>\uE004</font>` (+4 px advance). The client right-aligns the whole value, spacer included, which moves the value 4 px left of the panel's last pixel, inside the 2 px frame.
- The panel art fits the shipped 15-line sidebar and its 129 px width. If you add or remove lines, or a long value widens the sidebar, the art no longer matches the client's box: the panel glyph stays 133×145 and is centered in the box, and the client shows at most 15 lines.
- The logo is drawn on the sidebar title line. It rises 5 px above the title strip (6 px above the title text line) and covers the first two lines of the sidebar, which is why lines 1–2 of the sidebar are `""`. Keep two empty lines under the title, keep the title string as shipped, and keep the last sidebar line empty so the panel has its bottom padding.

### What was checked for the Sonion UI

- `tab/config.yml` and `tab/groups.yml` load as valid YAML in Python PyYAML, and TAB's own SnakeYAML loader accepted both on start and on `/tab reload` (TAB 6.2.1 and 6.3.0). All MiniMessage parse checks (every header, footer, player list, belowname, scoreboard title and both halves of each `||` line, plus the `tabprefix`, `customtabname` and `tabsuffix` values of `tab/groups.yml`) pass with Adventure MiniMessage 5.2.0 from the Paper 26.2 server libraries, and the `<font:sonion:ui>` style comes out as `"font":"sonion:ui"` in the serialized components.
- **Live TAB tests on Paper 26.2 build 135 with 26.2 bot connections (NMS implementation `paper_26_2`):**
  - Current configs (TAB 6.3.0 + LuckPerms 5.5.95, rank badge run): with only `tab/config.yml` and `tab/groups.yml` copied into `plugins/TAB/`, TAB loaded both files without errors (only the two harmless v7 belowname key warnings and the missing `%objective_ds_money%` expansion warning). The bot received the scoreboard objective title `{"font":"sonion:ui","text":"\uE002\uE01C\uE003\uE000"}`, the 15-line sidebar, and the tab header (7 `sonion:ui` glyphs) and footer packets. Earlier runs also verified the belowname star title and coin/trophy number format. After setting the bot's group to each of `media`, `manager`, `owner`, `co_owner`, `developer`, `head_developer`, `head_admin`, `admin`, `helper`, `head_builder`, `builder` and `default`, the `player_info` packets contained `font:ranks:ui` with the matching glyph (`U+E100`…`U+E10B`) and the `teams` packets carried the same glyph as the nametag prefix; a player with no matching group showed `U+E10B` (MEMBER). The 12 `/lp group <rank> meta setprefix 100 "&#RRGGBB&lLABEL &r"` commands all succeeded, and `/lp group owner info` showed `Prefix: "OWNER "`. On 6.3.0 TAB converted config version 7 → 8 on start.
  - Earlier Sonion runs (TAB 6.2.1 and 6.3.0): the sidebar, tab header/footer, belowname, ping column, `/tab reload` and the config-version conversion were tested the same way. TAB defaults first, then both files copied in and `/tab reload` sent while the bot was online: before the reload the bot saw TAB's default header and plain white name; after `[TAB] Successfully reloaded` it saw the Sonion header/footer, 15-line sidebar and belowname objective. Those runs used an earlier `groups.yml` (Sonion star + `%luckperms-prefix%` + `»` tab name), which the rank badges replace.
  On the test servers the placeholder-dependent values (`%ds_balance%`, `%rankup_rank%`, `%objective_ds_money%`) stayed literal and TAB logged a placeholder warning for `%objective_ds_money%`, because PlaceholderAPI and the economy/rankup expansions are not installed there. Values the server resolves were sent correctly (`%player%`, `%online%`, `%staffonline%`, `%ping%`, `%world%`, `%time%`, `%memory-used%`). With the `format` key removed, TAB logged no `unknown key` warning; the only config warnings are the two harmless ones for the belowname keys the v7 file does not have (`disable-condition`, `view-distance`). A test with the default `groups.yml` (only `tab/config.yml` replaced) showed the plain white name in the player list, which is why `tab/groups.yml` is a required step.
- **Rank badge checks:** `resourcepack/assets/ranks/font/ui.json` parses with the 26.2 client jar's own font codec (`FontManager$FontDefinitionFile.CODEC`): all 12 providers are bitmap glyphs with `ascent: 8`, `height: 9`, a 1×1 charset cell (`\uE100`…`\uE10B`) and files `ranks:font/<name>.png`. The 12 RGBA PNGs are each 9 px tall and 41–95 px wide (MEDIA/OWNER 41, MANAGER 53, CO_OWNER 59, DEVELOPER 65, HEAD DEVELOPER 95, HEAD ADMIN 71, ADMIN 41, HELPER 47, HEAD BUILDER 83, BUILDER 53, MEMBER 47); the 26.2 advance rule gives width + 1 px. `tab/groups.yml` has 13 sections (`_DEFAULT_` and the 12 ranks), and every `tabprefix` / `tagprefix` uses the glyph for its group. Geometry was checked against the 26.2 client bytecode: tab-list rows advance 9 px (`PlayerTabOverlay`), a bitmap glyph draws from `y + 7 − ascent` to that plus `height` (`GlyphBitmap.getTop`/`getBottom`, so `y − 1` to `y + 8` here), and the nametag background box covers `y − 1` to `y + 9` (`Font$PreparedTextBuilder.markBackground`), so the 9 px badge fits both without overlapping the next tab row. The 12 badges, `docs/rank_badges_preview.png` and the updated `docs/sonion_tablist_preview.png` were rendered with the generator and viewed. **The badges were not viewed in a normal game client window.**
- The `sonion:ui` font file was parsed with the 26.2 client jar's own font codec (`GlyphProviderDefinition.Conditional.CODEC`, which dispatches `"type": "bitmap"` to `BitmapProvider.Definition` and `"type": "space"` to `SpaceProvider.Definition`): all 5 providers (4 bitmap and 1 space) and all 18 code points (`U+E000`–`U+E004`, `U+E010`–`U+E01C`) parse, and the 18 code points used in `tab/config.yml` are exactly the ones the font defines. **The first build of this pack had a broken `ui.json`:** its `chars` values were lists of one-character strings, and 26.2 needs each `chars` entry to be a string with one code point per glyph cell. The client rejects the old file with `Not a string: [...] ... Expected to find data in codepoint grid`, so the font did not load and the game drew white missing-glyph boxes in the sidebar (as reported with a screenshot). The generator now writes row strings. The client's bitmap loader (`BitmapProvider.Definition.load`, with the client's own PNG decoder) decoded the four PNGs from the ZIP and returned the 15 bitmap glyphs with advances 129 (logo), 128 (divider), 14 (icons) and 134 px (panel), and the space provider returned the three float advances -2, -132 and +4 px. The file and the advances were checked with the codec and loader from the ZIP, not in a game window.
- Glyph metrics were taken from the vanilla 26.2 bitmap font code and textures: the logo uses `ascent: 13, height: 28`, the divider uses `ascent: 7, height: 7`, the 13×9 icons use `ascent: 7, height: 9`, and the 133×145 panel uses `ascent: 8, height: 145`. With the 26.2 advance rule (`int(actualWidth × height / cellHeight + 0.5) + 1`) the logo advances 129 px, the divider 128 px (126 px of art in a 127 px cell), every icon 14 px and the panel 134 px (133 + 1), so `" <icon> <text>"` puts the label 22 px right of the row start, as in the mock-up. The panel's top is at `titleY + 7 − 8 = titleY − 1`, the first row of the client's box (where `titleY` is the title text y, 9 px above line 0), and its 145 rows end at `titleY + 143`, the last box row for 15 sidebar lines (`yEnd = guiHeight/2 + 15·9/3`, body bottom `yEnd − 1`). Line widths were measured with the vanilla 26.2 `ascii.png` and `space` advances (bold adds 1 px per glyph): with sample values the text rows measure 79–119 px including the 4 px value spacer (the footer is the widest), the divider advances 128 px, and the title (-2 + 134 − 132 + 129) and logo are 129 px, so the sidebar stays 129 px wide. `Hud.displayScoreboardSidebar` fills the box, draws the title at `x = contentX + W/2 − titleWidth/2` (contentX for a 129 px title), then the lines with the name at contentX and the value at `rightEdge − scoreWidth`, all with drop shadow off: the panel glyph is painted first over the box, the logo over the panel, and the values last (ending 4 px inside the box edge with the +4 px spacer); the mock-up draws them the same way, and the player row is bold white like `tab/config.yml`. The 26.2 code accepts float and negative space advances (`Codec.FLOAT`), adds every glyph advance when it positions text (`Font$PreparedTextBuilder.accept`) and does not clip glyphs, which is what lets the title paint the panel behind the text.
- HUD sprite sizes match the vanilla 26.2 sprites exactly (182×22 hotbar; 24×23 selection; 29×24 offhand; 182×5 XP bar; 18×18 hotbar attack indicator; 16×4 and 16×16 crosshair attack indicator). The hotbar slot cells (20 px wide, x = 1 + 20·slot, rows 1–20 inside the 182×22 bar), item windows (16×16 at the same offsets), selection item window (16×16 at the same offset) and offhand frame bounds were copied from the vanilla texture layout, so items, selection and offhand align as in vanilla. The three crosshair sprites use the same pixel masks as the vanilla 26.2 sprites (same sword silhouette and plus mark), so the client crops and swaps them the same way. Their colors were chosen against the client's real blend: in the 26.2 client bytecode `RenderPipelines.CROSSHAIR` uses `BlendFunction.INVERT` (`raw + scene − 2·raw·scene` per channel, transparent pixels discarded), and both the preview mock-up and the color table above were rendered with that formula on test backgrounds.
- Inventory textures were checked against the vanilla 26.2 client jar: `inventory.png`, `tab_items.png`, `tab_inventory.png` and `tab_item_search.png` are 256×256 sheets whose opaque pixels in the blitted region match the vanilla texture pixel for pixel (0 extra, 0 missing), and the 28 creative tab sprites have pixel-identical alpha masks to vanilla (0 of 28 differ). The slot cells were located independently by template-matching the vanilla 26.2 textures (not from generator constants): 46 in `inventory.png` (armor column x 7, y 7/25/43/61; offhand 76, 61; crafting 97/115 × 17/35; result 153, 27; main grid x 7+18·c, y 83/101/119; hotbar row y 141), 54 in `tab_items.png` and `tab_item_search.png` (x 8+18·c, y 17/35/53/71/89 and hotbar row y 111), and 41 in `tab_inventory.png` (top slots 53,5 / 107,5 / 34,19 / 53,32 / 107,32; 3×9 grid x 8+18·c, y 53/71/89; hotbar row y 111). Each of those cells in the pack has an opaque dark chocolate 16×16 item window with a burnt-orange rim (interior luminance 23–48 of 255). The `tab_inventory.png` preview window frame is intact at 73..104, 6..48, with no stray slot grid around it, and the X slot at 172, 111 is opaque and dark in the centre with the bright X. The label areas behind the dark-gray text have a light background (luminance 219–230 of 255 behind "Crafting" and the creative title), and the search field interior is dark (luminance 23–28) for the white search text. The 5 recoloured empty-slot icons keep the vanilla pixel masks (light tan `#E4BC86`). The pack ZIP contains 51 PNGs under `textures/gui/` and every JSON file in it is valid.
- **Chest window and item-slot match (`generic_54.png`)** were checked against the 26.2 client draw code: the file is 256×256 RGBA. The client draws the top slice rows 0..rows×18+16 and then the 96 px bottom slice from source row 126 at the same y (222 px used for 6 rows, 132 px for 1 row). In every 1–6-row top slice the orange side trim reaches the cut row, and the first and last columns keep the `#241007` outline. All 54 top cell windows (rows 0–5) and all 36 bottom inventory cell windows (3×9 + hotbar) are pixel-identical to the 16×16 `slot` tile. The top frame uses the warm palette (`#F3A13A`, `#DC7C20`, `#8A3E10` trim, `#241007` outline, typical slot interior `#36190C`, outer cell rim `#48200A`), the chest title area is dark (luminance 38–42) for the white title, and the label strip behind "Inventory" is cream (luminance 193–226 behind the label, 214–226 beside it) for the dark-gray label. The pack has 31 complete menu tile sets (item definition, model, 16×16 texture), and every tile name referenced in `FoodMenu`, `RecipeBookMenu` and `CookMenu` exists. The 26 parchment-page two-layer item models (`assets/foodpack/items/page/`: 19 foods, 4 armor pieces, oven, pan and nav arrow) use `minecraft:item/generated` with `layer0` set to `foodpack:item/menu/page_bg` and the icon in `layer1` (for `oven` and `pan`, flat 16×16 icons at `textures/item/ui/oven.png` and `pan.png`; for `nav_arrow`, `minecraft:item/arrow`). The 14 result two-layer models (`assets/foodpack/items/result/`) use the dish texture in `layer0` and `foodpack:item/ui/result_ring` in `layer1`. The 16×16 `textures/item/ui/result_ring.png` keeps exactly the 84 bright ring pixels of the `result` tile and is transparent in the centre and corners. Every model reference in every pack item definition exists in the pack or the 26.2 client jar, every texture referenced by a `foodpack` model exists, and all 26 page and 14 result model files declare `parent: minecraft:item/generated` with layers 0 and 1 resolving to real textures. The 26.2 `ItemModelGenerator` accepts `layer0`–`layer4` and offsets each layer by 0.1, so later layers draw in front.
- **Not checked in a graphical client.** The mock-ups above use the real logo, icon, divider, sidebar panel, hotbar, crosshair, inventory, tab and item sprites, but their text is rendered with VT323 instead of Minecraft's font, the logo-overlap spacing was calculated from the client code, and the player heads, the tab list panel and the figure in the inventory preview windows are mock art. The actual in-game look of the sidebar, header/footer, tab list names and icons, hotbar, selection glow, XP bar, hotbar attack indicator, crosshair attack indicator, survival inventory, creative inventory tabs, scroller and X slot was not viewed in a normal game client. The inventory layout (panel outline, slot cells, player preview boxes, search field, scroll track, tab positions and draw order, label positions and colors) was read from the 26.2 client jar bytecode and the vanilla textures; a composite of the creative screen tabs was rendered in Python with the client's draw order and checked for joins. The crosshair preview uses the real sprites and the invert formula from the client code on flat test colors, not a real world scene. The font file in the earlier ZIP failed in the client (a real-client screenshot showed white boxes in place of the glyphs); the corrected file is accepted by the 26.2 font codec and its bitmap loader, but the fixed glyphs were not viewed in a game window either. The decorated sidebar panel uses negative and positive float space advances in the title and values; those advances, the 129 px title width, the panel geometry and the draw order (box fill, title/panel, logo, lines) were checked in the 26.2 font codec, loader and client bytecode and drawn in the mock-up, but the panel itself was not viewed in a game window. The rank badges, the updated tab list mock-up and the badge preview were likewise rendered in Python with the real badge PNGs; the badge glyphs were not viewed in a normal game window. The bot connection used a Mineflayer client.

## Oven and Frying Pan cooking

![Oven and Frying Pan cooking mock-up](docs/cooking_preview.png)

*Generated mock-up of the Oven with the Frying Pan on top, the 14 SonionCooking dishes, and the cooking steps. It is not a screenshot.*

![Oven menu mock-up](docs/cook_menu_preview.png)

*Generated mock-up of the 27-slot, warm brown and cream furnace-style Oven menu while cooking (left) and when the dish is ready (right), drawn with the pack's real `generic_54.png` chest texture and tiles. It is not a screenshot; in game the Cook button is a vanilla furnace item, the Recipe Book button is a vanilla knowledge book item, the pan slot holds the 3D Frying Pan item, and a ready dish is a display-only two-layer model inside the gold ring (taking it gives a plain dish item).*

1. **Craft the Oven** (`III` / `ICI` / `BBB`: 5 Iron Ingots, a Campfire, 3 Bricks) and the **Frying Pan** (`  S` / `I I` / `III`: a Stick and 5 Iron Ingots). `/customfoods give <player> oven` and `/customfoods give <player> pan` also give them.
2. **Place the Oven:** hold it and right-click the top face of a solid block (Survival or Creative). The oven goes into the air cell above, and its door turns toward you.
3. **Set the Pan on top:** hold the Frying Pan and right-click the placed Oven. The pan goes onto the cooktop. Shift-right-click the Oven to take the pan back (only when the oven is idle).
4. **Open the cooking menu:** right-click the Oven. The menu is a 27-slot chest shaped like a furnace, with a dark chocolate panel and orange frame: 2×2 orange-rimmed ingredient slots on the left, a flame tile over the pan slot, a progress arrow pointing to the result ring, a furnace-shaped Cook button under the arrow, and the cream player inventory below. Without a pan on top, the action bar says `Place a Frying Pan on the oven first...`.
5. **Add ingredients:** pick them up in your inventory and click an ingredient slot (left-click moves the whole stack in, right-click moves one item), or shift-click an ingredient to move it in. Only items used by an oven recipe go in. The Cook button shows `Cook: <Dish>` when the ingredients match a recipe.
6. **Cook:** click the Cook button. Cooking takes 4 to 12 seconds. The flame and progress arrow tiles fill as the dish cooks, and the button shows `Cooking <Dish>...` with a progress bar and the time left. You can close the menu: the oven keeps cooking.
7. **Take the dish:** when it is ready, the flame and arrow are full, the button shows `<Dish> is ready!`, and the dish appears in the result slot. Click the result slot to take it (it goes onto your cursor).

### Oven recipes (14 dishes)

Open the **Recipe Book** with the book button in the cooking menu to see all 14 recipes with their ingredients and cook times. It is a framed parchment page inside the dark frame, with the dishes on cream cells that match the page and the cream player inventory below. Click a dish in the Recipe Book to move its ingredients from your inventory into the oven and return to the cooking menu. The four oven ingredient slots must be empty first; if they hold items, the action bar says `Take the items out of the oven slots first.` If you do not have everything, the action bar lists what is missing (`Missing: 1x Egg, ...`).

![Recipe Book mock-up](docs/recipe_book_preview.png)

*Generated mock-up of the Recipe Book: 14 dishes on cream cells on a framed parchment page, with the cream inventory below. It is not a screenshot.*

| Dish | Ingredients | Cook time | Effect for 3 minutes | Hunger | Saturation | Eat time |
| --- | --- | --- | --- | --- | --- | --- |
| **Fried Egg** | 1x Egg | 4 s | +10% movement speed, +2 max health (1 heart) | 6 | 6.0 | 1.2 s |
| **Bacon** | 1x Raw Porkchop | 5 s | +15% movement speed, +2 max health (1 heart) | 6 | 8.0 | 1.0 s |
| **Cheesy Omelette** | 2x Egg + 1x Block of Cheese | 6 s | +20% movement speed, +4 max health (2 hearts) | 10 | 12.0 | 1.8 s |
| **Breakfast Plate** | 1x Egg + 1x Bread + 1x Bacon | 6 s | +15% movement speed, +4 max health (2 hearts) | 12 | 14.0 | 2.2 s |
| **Pancakes** | 2x Wheat + 1x Egg + 1x Sugar | 6 s | +20% movement speed | 9 | 10.0 | 1.8 s |
| **Chorus Crepe** | 1x Chorus Fruit + 1x Egg + 1x Sugar | 5 s | +20% movement speed, +2 max health (1 heart), Regeneration I | 10 | 12.0 | 1.8 s |
| **Donut** | 1x Wheat + 1x Egg + 1x Sugar + 1x Sweet Berries | 7 s | +20% movement speed, +2 max health (1 heart) | 9 | 10.0 | 1.6 s |
| **Fish and Chips** | 1x Raw Cod + 1x Potato | 8 s | +10% movement speed, +4 max health (2 hearts) | 12 | 14.0 | 2.2 s |
| **Seared Salmon** | 1x Raw Salmon + 1x Sweet Berries | 7 s | +10% movement speed, Regeneration I | 10 | 12.0 | 2.0 s |
| **Steak Dinner** | 1x Cooked Beef + 1x Carrot + 1x Potato | 9 s | +8 max health (4 hearts), Regeneration I | 14 | 16.0 | 2.6 s |
| **Chicken Nuggets** | 1x Raw Chicken + 1x Egg + 1x Wheat | 6 s | +10% movement speed, +2 max health (1 heart) | 10 | 11.0 | 1.8 s |
| **Veggie Stir-Fry** | 1x Carrot + 1x Beetroot + 1x Wheat + 1x Brown Mushroom | 7 s | +25% movement speed | 8 | 8.0 | 1.6 s |
| **Loaded Fries** | 1x Potato + 1x Bacon + 1x Block of Cheese | 8 s | +20% size, -10% movement speed, +2 max health (1 heart) | 12 | 14.0 | 2.2 s |
| **Gourmet Meal** | 1x Burger + 1x Fried Egg + 1x Bacon + 1x Grilled Cheese | 12 s | +40% size, +25% movement speed, +10 max health (5 hearts), Regeneration I | 20 | 20.0 | 3.0 s |

- The four slots together must hold exactly the listed ingredients and nothing else. Counts add up across slots: `2x Egg` can be two eggs in one slot or one egg in each of two slots. Extra items do not count.
- Ingredients that are custom foods must be genuine plugin items: **Block of Cheese**, **Burger**, **Fried Egg**, **Bacon**, and **Grilled Cheese** (a plain cookie or a visuals-only cookie does not count). All other ingredients are normal vanilla items.
- Four oven dishes grant **Regeneration I**: **Seared Salmon**, **Chorus Crepe**, **Steak Dinner**, and **Gourmet Meal**.
- **Upgrading from v1.4.0:** five cooked dish ids were replaced by SonionCooking dishes: `hash_browns` → `breakfast_plate`, `french_toast` → `chorus_crepe`, `waffles` → `donut`, `roast_chicken` → `steak_dinner`, and `beef_stew` → `nuggets`. Old items with those five ids are no longer recognized by the plugin and show as plain vanilla cookies; use the new dish ids, or cook or give the new dishes instead.
- Cooked dishes are eaten like the classic foods: hold right-click for 1.0 to 3.0 seconds. They use the same 3-minute timer rules as the other foods (one food effect at a time; the same dish refreshes the timer).
- To get a cooked dish again, cook it again. The 14 cooked dishes are **not** crafted at a crafting table.
- The oven cooks one dish at a time. Ingredients are used up when cooking starts.
- While a dish is cooking or waiting in the result slot, the oven is busy: you cannot change the ingredients, add or remove the pan, or start another dish. Take the result first.
- A dish finishes on time even when its chunk is unloaded or the server restarts. The end time is saved on the oven.
- **Break the Oven:** left-click (attack) the placed Oven in Survival or Creative. It drops the Oven item, the Frying Pan if one is on top, the ingredients in the slots, and a finished dish waiting in the result slot. In Creative the oven breaks and drops nothing.
- The Oven also breaks and drops its items when its support block is broken or moved by a piston, when a block or liquid tries to take its cell or the cell above it, or when an explosion reaches it. You cannot place a block into the Oven's cell or into the cell above it.
- **The resource pack is required for the Oven and Pan models.** Without it, the placed Oven and Pan do not show their 3D models, but placing, opening the menu and cooking still work.

## What each food does

All effects last **3:00**. Every stack holds **16** items. Burger, Orange Juice, Grilled Cheese, and Mozzarella Sticks are eaten (or drunk) from the hand. The 14 cooked dishes are eaten the same way (see the table in [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking)). **Block of Cheese is placed in the world and eaten in 7 slices, like cake.** Slices can be eaten even when you are full, like every other Tasty Treats food.

| Food | How to use it | Effect for 3 minutes | Hunger restored |
| --- | --- | --- | --- |
| **Burger** | Eat (1.8 s) | **+35% size**, **-25% movement speed**, **+8 max health (4 extra hearts)** | 10 |
| **Orange Juice** | Drink (1.6 s) | **-30% size**, **+35% movement speed** | 4 |
| **Grilled Cheese** | Eat (2.0 s) | **-35% movement speed**, **Regeneration I** | 8 |
| **Mozzarella Sticks** | Eat (1.2 s) | **+20% movement speed**, **+4 max health (2 extra hearts)** | 6 |
| **Block of Cheese** | Place, then right-click for 1 of 7 slices | Per slice: **-40% movement speed**, **+12 max health (6 extra hearts)** | 2 per slice (+2.0 saturation per slice) |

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
- Block of Cheese: `A whole block of cheese. Place it, then eat it slice by slice like cake.` (italic flavor line), `Each slice (7 per block):`, `-40% Movement Speed`, `+12 Max Health (6 hearts)`, `Duration: 3:00`

### Placeable Block of Cheese (7 slices, like cake)

Block of Cheese is a placeable food. You cannot eat it from your hand: the item has no food or consumable component.

1. **Place it:** hold a Block of Cheese in your main hand and right-click the **top face** of a solid block. The cheese goes into the air cell above it. Survival and Creative only; Survival uses 1 item. You hear a squishy slime-block place sound.
2. **Eat a slice:** right-click the placed cheese with anything (or nothing) in your main hand. Off-hand right-click does nothing. Each slice:
   - restores **2 hunger** and **2.0 saturation** (saturation never goes above your food level),
   - applies or refreshes the **Block of Cheese effect for 3:00** (-40% movement speed, +12 max health / 6 extra hearts), even when you are full,
   - shows `Block of Cheese: N slices left` (or `1 slice left`) on the action bar,
   - plays an eat sound and drops cheese crumbs.
3. **Watch it shrink:** the placed block is a 3D model, 14×8×14 pixels. Every slice removes 2 pixels from one side. The 7 stages use the models `foodpack:cheese/bites_0` (whole) to `foodpack:cheese/bites_6` (one slice left).
4. **Finish it:** the seventh slice removes the block, shows `Block of Cheese eaten!`, and drops nothing.
5. **Break it:** left-click (attack) the placed cheese. An untouched block (0 slices eaten) drops **1 Block of Cheese** item (Survival only). A partly eaten block drops **nothing**, like a partly eaten cake.

Rules:

- The placed cheese is not a real block. It is an **ItemDisplay** (the cheese model) plus an **Interaction** entity (the click area) in an air cell. It does not block movement or building, and both entities are saved with the world.
- A block cannot be placed into the cheese cell while cheese is there.
- The cheese breaks (dropping the item only if untouched) when its support block is broken or moved by a piston, when a block or piston head is pushed into its cell, when an explosion destroys its support block or its cell, or when liquid flows into the cell.
- Only a genuine plugin Block of Cheese places cheese. A plain cookie or a visuals-only cookie with `custom_model_data=block_of_cheese` does nothing.
- Any player can take a slice from the same placed cheese. The effect rules above apply to each slice: one food effect at a time, the same food refreshes the timer, and the timer survives logout and restart.
- **The resource pack is required for the placed model.** Without it the placed block does not show the cheese model, though eating and breaking still work.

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

Every classic food, armor piece, and cookware item has a crafting recipe (11 in total). The 14 cooked dishes are not crafted: cook them in the Oven (see [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking)). The recipes work in the 2×2 inventory grid and in a crafting table, and produce the genuine plugin items with their name, lore, model, food values, or armor stats.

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
| **Oven** | Shaped 3×3 (`III` / `ICI` / `BBB`) | 5 Iron Ingot + 1 Campfire + 3 Bricks | 1 |
| **Frying Pan** | Shaped 3×3 (`  S` / `I I` / `III`) | 1 Stick + 5 Iron Ingot | 1 |

- **Block of Cheese** is the base of the cheese recipes. Craft it first from honeycomb and sugar, or take it from the menu. The crafted item is the placeable Block of Cheese: place it and eat it in slices.
- For **Block of Cheese**, the three honeycomb and the sugar fill a 2×2 square, with the sugar in the bottom-right corner of that square (`HH` on top, `HS` below).
- For **Burger**, put the bread above and below the cooked beef in a vertical column.
- For **Oven**, fill the top row with 3 iron ingots, put an iron ingot, a campfire and an iron ingot in the middle row, and fill the bottom row with 3 bricks. For **Frying Pan**, put a stick in the top-right corner, iron ingots in the left and right cells of the middle row, and 3 iron ingots in the bottom row.
- Wherever a recipe lists **Block of Cheese**, it accepts only a genuine Block of Cheese made by the plugin. A plain cookie or a different custom food cannot stand in for it. All other ingredients are normal vanilla items.
- Shaped recipes can sit anywhere in a crafting table grid.
- The recipe ids are `tastytreats:<item id>`: `block_of_cheese`, `burger`, `orange_juice`, `grilled_cheese`, `mozzarella_sticks`, `cheese_helmet`, `cheese_chestplate`, `cheese_leggings`, `cheese_boots`, `oven`, `pan`.
- The recipes are added when the plugin starts and removed when the plugin stops. On startup the plugin replaces any recipe that already uses one of its ids. If a recipe cannot be registered, the server log shows a warning.
- The resource pack is not needed to craft. It is needed only for the custom item models, the menu frame, the Sonion sidebar/tab-list glyphs, the HUD sprites and the inventory textures.

## Menu GUI

Run **`/customfoods`** in game to open the Tasty Treats menu. `/customfoods menu`, `/customfoods gui`, and `/food` open it too.

![Tasty Treats menu mock-up](docs/gui_preview.png)

*This image is a generated mock-up of the two `/customfoods` menu pages (Main and Cooked Dishes), drawn from the pack's real warm brown, amber and cream tile art and `generic_54.png` chest texture. It is not a screenshot from a Minecraft client.*

- The `/customfoods` menu is a 54-slot chest with a plain white title (`Tasty Treats`, no gradient) on the dark chocolate title bar, a framed parchment page with orange and amber trim and sparkle accents, and the cream player inventory below. Food, armor, cookware and arrow buttons use two-layer page models that draw the `page_bg` tile behind the icon, so each item cell matches the parchment page. The frame and background use custom tiles from the resource pack. Without the resource pack, those slots show paper. The menu has **two pages**.
- **Main page:** the five classic foods sit in the second row, in this order: Burger, Orange Juice, Grilled Cheese, Mozzarella Sticks, Block of Cheese. The four Cheese Armor pieces sit in the fourth row (slots 28, 30, 32, and 34): helmet, chestplate, leggings, boots. The arrow at slot 40 (`Cooked Dishes`) opens the second page.
- **Cooked Dishes page:** the 14 SonionCooking oven dishes sit in two rows of seven (slots 10–16 and 19–25). The **Oven** and **Frying Pan** buttons sit below them (slots 30 and 32). The arrow at slot 40 (`Back to Foods`) returns to the Main page.
- The **Oven menu** (right-click a placed Oven with a pan on top) is a separate 27-slot, furnace-shaped chest with the plain white title `Oven`; see the mock-up in [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking) and the layout in [Oven and Frying Pan cooking (technical)](#oven-and-frying-pan-cooking-1).
- Each item shows its normal name, lore, and stats, plus its recipe and how to take it. Classic foods and cookware show `Craft: ...`; cooked dishes show `Oven: ...` with their ingredients and cook time (for example `Oven: 2x Egg + 1x Block of Cheese (6s)`).
- **Classic foods and cooked dishes:** click or right-click to take a stack of **16**. **Shift-click** to take **1**. The Block of Cheese button gives the placeable item, the same one you craft.
- **Armor:** click to take **1** piece. **Oven and Frying Pan:** click to take **1** item.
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
3. Restart the server. Check the console for: `TastyTreats enabled: 19 custom foods (14 cooked in the Oven), Oven + Frying Pan cooking, Cheese Armor, crafting recipes, /customfoods menu, placeable cheese block, 3-minute effects, Paper 26.2.`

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
resource-pack-sha1=d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66
```

Restart the server. Players get a resource pack prompt when they join. Add `require-resource-pack=true` only if you want to force the pack. If GitHub is slow or blocked for your players, upload the same ZIP to your own web host and change the URL.

### 3. Give foods, cookware, and armor in game

```text
/customfoods
/customfoods give <player> <food|oven|pan> [amount]
/customfoods armor <player> [piece]
```

Examples:

```text
/customfoods
/customfoods give Steve burger 2
/customfoods give Steve mozzarella_sticks 3
/customfoods give Steve block_of_cheese 1
/customfoods give Steve fried_egg 4
/customfoods give Steve oven 1
/customfoods give Steve pan 1
/customfoods armor Steve
/customfoods armor Steve helmet
```

- `/customfoods` (or `/customfoods menu` / `/customfoods gui`) opens the chest menu where you can take foods, the Oven, the Frying Pan, and armor with one click. See [Menu GUI](#menu-gui).
- Or craft the items with the [crafting recipes](#crafting-recipes).
- Classic foods: `burger`, `orange_juice`, `grilled_cheese`, `mozzarella_sticks`, `block_of_cheese`. Cooked dishes: `fried_egg`, `bacon`, `cheesy_omelette`, `breakfast_plate`, `pancakes`, `chorus_crepe`, `donut`, `fish_and_chips`, `seared_salmon`, `steak_dinner`, `nuggets`, `veggie_stir_fry`, `loaded_fries`, `gourmet_meal`. Cookware: `oven` (alias `stove`) and `pan` (aliases `frying_pan`, `skillet`).
- Food amount: `1` to `64`. Larger amounts are split into stacks of 16. Leftovers drop at the player's feet if their inventory is full. Cookware stacks to 16.
- Armor: leave out the piece (or use `set` / `all`) to give all four pieces. Use `helmet`, `chestplate`, `leggings`, or `boots` to give one piece. Full ids such as `cheese_helmet` also work.
- Hold right-click for 1.0–3.0 seconds to eat or drink a hand-held food or cooked dish. Block of Cheese is placeable: right-click the top of a solid block to place it, then right-click the placed cheese to eat a slice (see [Placeable Block of Cheese](#placeable-block-of-cheese-7-slices-like-cake)). Right-click armor or drag it onto an armor slot to wear it. Place the Oven, set the Pan on top, and right-click the Oven to cook (see [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking)).
- `/customfoods list` shows all 19 foods (the five classic foods and the 14 oven dishes), the Oven and Frying Pan cooking steps, and every armor piece with its stats, mentions the crafting recipes, and adds a line that Block of Cheese is placeable and eaten in 7 slices.
- Command aliases: `/food`, `/cfood`, and `/treats`.
- From the server console, leave out the leading `/`. The console can use `list`, `give`, and `armor`, but cannot open the menu.

## How the custom data works

### Foods

- The base item is **`minecraft:cookie`**.
- The resource pack overrides the cookie item definition with a `minecraft:select` on `minecraft:custom_model_data` (`strings[0]`) with 19 cases:
  - the five classic foods: `burger` → `foodpack:item/burger`, `orange_juice` → `foodpack:item/orange_juice`, `grilled_cheese` → `foodpack:item/grilled_cheese`, `mozzarella_sticks` → `foodpack:item/mozzarella_sticks`, `block_of_cheese` → `foodpack:item/block_of_cheese`,
  - the 14 cooked dishes: `fried_egg`, `bacon`, `cheesy_omelette`, `breakfast_plate`, `pancakes`, `chorus_crepe`, `donut`, `fish_and_chips`, `seared_salmon`, `steak_dinner`, `nuggets`, `veggie_stir_fry`, `loaded_fries`, and `gourmet_meal`, each → `foodpack:item/<id>` (16×16 SonionCooking sprites, as is `burger`; the other classic foods and the armor keep 32×32 sprites),
  - anything else → the normal vanilla cookie model (`minecraft:item/cookie`).
- So a normal cookie looks and works exactly like a vanilla cookie. Only a cookie with one of those custom model data strings gets a new look.
- The model select is visual only. Gameplay uses the strict custom data gate below, so a cookie with only `custom_model_data` stays a normal vanilla cookie to the plugin.
- The plugin builds each custom food with:
  - `minecraft:custom_model_data={strings:["burger"]}` (or the matching food id) for the model,
  - `minecraft:custom_data={PublicBukkitValues:{"tastytreats:food":"burger"}}` as the required marker (Paper's persistent data container),
  - a non-italic custom name and lore,
  - `max_stack_size=16`, plus a custom `minecraft:food` and `minecraft:consumable` component for the hand-held foods (the four classic hand-held foods and the 14 cooked dishes). Block of Cheese has **no** food or consumable component, so it cannot be eaten from the hand; it is placeable instead.
- When the plugin checks a cookie, it requires **both** `minecraft:cookie` and the `tastytreats:food` custom data marker. A cookie with only `custom_model_data` shows the custom model, but it has no plugin name or lore and gives no 3-minute effect.
- When a player finishes eating a hand-held food with the marker, the plugin applies the timed attribute modifiers and, for Grilled Cheese, Regeneration I. For Block of Cheese, each slice of a placed block applies the effect (see below).
- Player effects use transient attribute modifiers and are saved as a food id and end time in the player's persistent data. Extra current health from Burger, Mozzarella Sticks, or Block of Cheese is saved for the next login.

### Placeable Block of Cheese

- Without mods or a new block type, a placed cheese block is a pair of entities in the air cell above a solid block; the block cell itself stays air.
  - **Interaction** entity: hitbox width `0.875`, height `0.5`, at the block centre (feet level), responsive, silent, no gravity, persistent. This is the click area, about the size of a cake.
  - **ItemDisplay** entity: at the block centre, half a block higher (y + 0.5), billboard `FIXED`, item display transform `NONE`, silent, no gravity, persistent. It holds a `minecraft:paper` item with `minecraft:item_model=foodpack:cheese/bites_<n>`, where `n` is 0 (whole block) to 6 (one slice left).
- Both entities carry the persistent data marker `tastytreats:cheese_block = "block_of_cheese"`. The Interaction also stores `tastytreats:cheese_display` (UUID string of the display) and `tastytreats:cheese_bites` (integer 0–6). Unmarked interactions and displays are ignored, so only cheese made by the plugin can be eaten or broken. If the display is removed by something else, the next slice respawns it at the current bite stage.
- The resource pack adds:
  - `assets/foodpack/items/cheese/bites_0.json` to `bites_6.json`: item definitions that point to `foodpack:block/cheese/bites_<n>`,
  - `assets/foodpack/models/block/cheese/bites_0.json` to `bites_6.json`: each is one block element that is 8 pixels tall and starts 2 pixels further in from one side per bite (14, 12, 10, 8, 6, 4, 2 pixels wide),
  - `assets/foodpack/textures/block/cheese_top.png`, `cheese_side.png`, `cheese_cut.png`, and `cheese_bottom.png`: 32×32 RGBA textures (cheese top with holes and sheen, side with lower rind, pale cut face, darker bottom).
- **Placement:** right-clicking the top face of a solid block with a genuine Block of Cheese in the main hand (Survival or Creative) places cheese in the air cell above, if the cell is air, above a solid block, and has no cheese yet. Survival consumes 1 item. A slime-block place sound plays. Adventure and Spectator cannot place.
- **Eating:** right-clicking the marked Interaction (`PlayerInteractAtEntityEvent`, main hand) cancels the normal interaction and eats one slice: `cheese_bites` goes up by 1, the display item changes to the next `bites_<n>` model, hunger +2 and saturation +2.0 are set (clamped to 20 and to the food level) and sent to the client, the Block of Cheese effect is applied or refreshed, the action bar shows `Block of Cheese: N slices left` (or `Block of Cheese eaten!` on the last slice), and an eat sound plus sponge-coloured block-crumble particles play. The seventh slice removes both entities and drops nothing. Slices can be eaten at any hunger level (also at full hunger) and by any player, including in Creative.
- **Breaking:** left-clicking (attacking) the Interaction cancels the attack and breaks the cheese. An untouched block (0 bites) drops 1 genuine Block of Cheese item in Survival (no drop in Creative); a partly eaten block drops nothing, like cake. Breaking plays a slime-block break sound and crumble particles.
- **Protection and support:** a `BlockPlaceEvent` into the cheese cell is cancelled. The cheese is removed when its support block is broken, when its support is moved by a piston (extend or retract), when a block or piston head is pushed into its cell, when an explosion destroys its support block or its cell, or when liquid flows into the cell. An untouched cheese drops the item in these cases; a partly eaten one does not.

### Oven and Frying Pan cooking

- **Cookware items** are `minecraft:paper` items with `minecraft:item_model=foodpack:cook/oven` (Oven) or `foodpack:cook/pan` (Frying Pan), a custom name and lore, `max_stack_size=16`, and the custom data marker `tastytreats:cookware = "oven"` or `"pan"`. The Frying Pan item uses the 3D pan model itself (there is no separate pan item sprite). Only paper with that marker is cookware; a plain paper or a paper with only the item model does nothing.
- **Placed Oven:** without mods a plugin cannot add a block type, so a placed oven is a pair of entities in the air cell above a solid block. The block cell stays air, and the cell above the oven is kept free for the pan: an oven cannot be placed unless the cell above it is air, and liquid or a piston that enters the cell above also breaks the oven.
  - **Interaction** entity: at the cell bottom centre (x + 0.5, y, z + 0.5), hitbox width `0.9`, height `1.0`, responsive, silent, no gravity, persistent. The yaw is snapped to the nearest 90° and turned so the oven front faces the player who placed it (`snapYaw(playerYaw + 180)`).
  - **ItemDisplay** (oven): half a block above the base (base + 0.5), holding a paper item with `minecraft:item_model=foodpack:cook/oven`. Billboard `FIXED`, item display transform `NONE`, silent, no gravity, persistent, same yaw as the Interaction.
  - **ItemDisplay** (pan): at base + `1.5` blocks (the SonionCooking oven model is a full block, so its cooktop height is `1.0` block, plus the 0.5 display centre), holding a paper item with `minecraft:item_model=foodpack:cook/pan`, same settings and yaw as the oven display.
  - Display width and height stay at `0`, so the client never culls these custom models.
- **Markers and station data:** all three entities carry `tastytreats:oven = "oven"`. The Interaction's persistent data is the single source of truth: `tastytreats:oven_display` and `tastytreats:oven_pan` (UUID strings of the displays; `oven_pan` is present only while a pan is on the oven), `tastytreats:oven_yaw` (float), `tastytreats:oven_in0` to `tastytreats:oven_in3` (item stacks serialized with `ItemStack.serializeAsBytes()`), `tastytreats:oven_recipe` (recipe id), `tastytreats:oven_done` (byte 0 or 1), `tastytreats:oven_start`, and `tastytreats:oven_end` (epoch milliseconds). Unmarked interactions and displays are ignored. If a display is removed by something else, the next interaction with the oven re-creates it.
- **Cooking:** starting a dish checks the four ingredient slots against the 14 recipes (exact counts and kinds, and genuine plugin items for custom ingredients), clears the slots, and stores the recipe id plus the start and end times. Cooking is time based: when the end time has passed, the next periodic tick (every 10 ticks) or interaction sets the done flag, plays a bell, adds smoke, and shows `<Dish> is ready in the oven!` on the action bar to players within 5 blocks. While cooking, the oven puffs flame and smoke and plays a soft sizzle. `sync` also finishes due dishes, so a dish that became due while its chunk was unloaded or the server was down is done on the next load.
- **Breaking and support:** left-clicking (attacking) the Interaction breaks the oven. It removes the interaction and both displays, and in Survival drops the Oven item, the Frying Pan (if attached), the four ingredient slots, and a finished dish waiting in the result slot. The oven also breaks and drops its items when its support block is broken, moved by a piston, or destroyed by an explosion, when a block or piston head is pushed into the oven cell or the cell above it, or when liquid flows into either cell. A `BlockPlaceEvent` into the oven cell or the cell above is cancelled.
- **Resource pack files:** the pack adds `assets/foodpack/items/cook/oven.json` and `assets/foodpack/items/cook/pan.json` (both point to the models below), `assets/foodpack/models/block/cook/oven.json` and `assets/foodpack/models/block/cook/pan.json`, and eight 16×16 textures under `assets/foodpack/textures/block/cook/`: `oven_front`, `oven_side`, `oven_top`, `oven_metal`, `oven_knob`, `pan_metal`, `pan_inside`, and `pan_handle` (from the SonionCooking pack; the source files are in `tools/sonioncooking/`). There is no separate pan item sprite or `item/pan` model. The Oven model has 9 boxes: a full-block body, a front handle with two brackets, a raised burner on top (to 16.3 px), and four knobs that stick out in front (the handle reaches z = −1.4 px, the knobs z = −0.7 px). The Frying Pan model has 7 boxes: a floor, four low walls, and a two-part handle that reaches x = 24 px. Both keep the SonionCooking `gui` display transform, so the same models draw the Oven and Frying Pan item icons.
- **Menus:** `CookMenu` is a **27-slot** chest with the plain white title `Oven`, shaped like a furnace and drawn with the warm brown and cream `foodpack:menu/*` tiles. The frame uses 8 bevel border tiles (`border_tl`, `border_t`, `border_tr`, `border_l`, `border_r`, `border_bl`, `border_b`, `border_br`; the bottom corners sit at slots 18 and 26), the dark chocolate `bg` panel, and `slot` tiles for the empty ingredient slots. The four ingredient slots are `11, 12, 20, 21`, the flame tile is `13` (`flame_0` idle, `flame_1`–`flame_3` while cooking, full at ready), the progress arrow is `14` (`arrow_0` idle, `arrow_1`–`arrow_3` while cooking, `arrow_4` when ready), the result slot is `15` (the gold-ring `result` tile while empty; when ready, a display-only two-layer `foodpack:result/<dish>` model puts the dish inside the same gold ring, and taking it gives a fresh plain dish), the pan info button is `22`, the Cook button is `23` (a `minecraft:furnace` item), and the Recipe Book button is `25`. Open menus refresh every 10 ticks, so the flame and arrow move without reopening. Ingredient slots accept only items some recipe uses. Shift-clicking an ingredient in your inventory moves it into the oven. Clicks in your own inventory still work normally. `RecipeBookMenu` (54 slots, plain white title `Recipe Book`) uses the framed parchment page tiles (`page_bg`, the 8 `page_border_*` tiles and two `page_accent` sparkles at slots 28 and 34), with the 14 recipe buttons in slots 10–16 and 19–25; each button lists the ingredients, cook time, and `Click: load these ingredients from your inventory`, and the back arrow is at slot 40. Recipe dish buttons and the back arrow use the composite `foodpack:page/<id>` models, so they sit on the `page_bg` tile.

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

- The plugin registers eleven normal Bukkit recipes at startup with the keys `tastytreats:burger`, `tastytreats:orange_juice`, `tastytreats:block_of_cheese`, `tastytreats:grilled_cheese`, `tastytreats:mozzarella_sticks`, `tastytreats:cheese_helmet`, `tastytreats:cheese_chestplate`, `tastytreats:cheese_leggings`, `tastytreats:cheese_boots`, `tastytreats:oven`, and `tastytreats:pan`. It removes them when the plugin disables. The 14 cooked dishes are not crafting recipes.
- Each recipe result is built by the same food, armor, or cookware service as `/customfoods give`, so a crafted item has the custom data marker, custom name, lore, model, and components. A crafted Grilled Cheese, Cheese Helmet, Oven, or Frying Pan works like a given one.
- Normal ingredients use a material choice (for example any bread). **Block of Cheese** uses an exact item choice built from the plugin's Block of Cheese, so the ingredient must be a genuine Block of Cheese with its `tastytreats:food=block_of_cheese` marker and model data. A plain cookie does not match.
- A recipe result is a normal base item stack (`cookie` for foods, `diamond_*` for armor) that already carries all of the custom data described above.

### Menu GUI

- The `/customfoods` menu and the Recipe Book are 54-slot chest inventories with a plain white title, `Tasty Treats` / `Recipe Book` (`NamedTextColor.WHITE`, no gradient and no italics), and `CookMenu` uses the same plain style for `Oven`. White text stays readable on the dark chocolate title bar (luminance 38–42 behind the title).
- The frames, backgrounds, accents, empty slots, flame, arrow and result slots hold `minecraft:paper` items with `minecraft:item_model=foodpack:menu/<tile>` and `tooltip_display.hideTooltip=true`. The pack adds **31** 16×16 tiles under `assets/foodpack/items/menu/`, `assets/foodpack/models/item/menu/`, and `assets/foodpack/textures/item/menu/`: the 8 dark border tiles (`border_tl` … `border_br`), the dark panel `bg`, the gold sparkle `accent`, the dark `slot` tile (identical to the 16×16 item window in `generic_54.png`), the four flame stages `flame_0`–`flame_3`, the five progress arrow stages `arrow_0`–`arrow_4`, and the 11 new tiles for the parchment pages and result: `page_bg`, the 8 `page_border_*` tiles, `page_accent`, and `result` (a gold ring on a dark background).
- Parchment-page buttons use two-layer item models (`minecraft:item/generated`, layers 0 and 1): 26 item definitions and models under `assets/foodpack/items/page/` and `assets/foodpack/models/item/page/` (`layer0` is the `page_bg` model, `layer1` is the icon: 19 food textures, 4 armor textures, `foodpack:item/ui/oven`, `foodpack:item/ui/pan`, or `minecraft:item/arrow` for `nav_arrow`), and 14 under `assets/foodpack/items/result/` and `assets/foodpack/models/item/result/` (`layer0` is the dish texture, `layer1` is `foodpack:item/ui/result_ring`). `FoodMenu.pageModel` and `FoodMenu.resultModel` build those keys; `assets/foodpack/textures/item/ui/result_ring.png` holds the ring-only overlay (84 opaque pixels, transparent centre). Page buttons draw the page tile behind their icon, and the ring stays over a ready dish only in the Oven display slot (`OvenService.takeResult` returns a fresh plain dish item), so taken dishes have no ring.
- **Main page** (`navButton` at slot 40 opens the other page): food slots 11–15 and armor slots 28, 30, 32, 34 hold the real plugin items with extra lore lines: `Craft: <recipe>`, then `Click: ...` and `Shift-click: ...` hints. Slot 22 holds the accent tile.
- **Cooked Dishes page:** slots 10–16 and 19–25 hold the 14 cooked dishes with `Oven: <ingredients> (<N>s)`, then `Click: ...` and `Shift-click: ...` hints. Slots 30 and 32 hold the Oven and Frying Pan with `Craft: ...` and `Click: take one`. Slots 28 and 34 hold accent tiles; slot 40 is the `Back to Foods` arrow.
- All clicks and drags are cancelled while the menu is open, so the menu is read-only. A click on a classic food or cooked dish button gives 16 of that food and a shift-click gives 1. A click on an armor button gives that piece; a click on the Oven or Frying Pan gives 1. Every other slot, and every click in the player's own inventory, does nothing. The arrow at slot 40 switches pages.
- Taking an item needs `tastytreats.give`. A player without it gets a red message and a villager "no" sound. Leftovers from a full inventory drop at the player's feet, and the action bar says how many dropped.

**Why is a plugin included?** A resource pack can only change how items look. It cannot make an item give effects, add custom lore, set armor stats or enchantments, or check a full set. The plugin supplies the edible behavior, stats, effects, names, and lore. You need both for the full experience.

## Commands and permissions

| Command | What it does |
| --- | --- | --- |
| `/customfoods`, `/customfoods menu`, `/customfoods gui` | Opens the Tasty Treats chest menu (players only). |
| `/customfoods give <player> <food|oven|pan> [amount]` | Gives custom food items, the Oven, or the Frying Pan to an online player. |
| `/customfoods armor <player> [piece]` | Gives the full Cheese Armor set, or one piece (`helmet`, `chestplate`, `leggings`, `boots`). |
| `/customfoods list` | Lists the 19 foods, the Oven and Frying Pan cooking steps, the four armor pieces, their stats, the set bonus, and the crafting recipes hint. |
| `/food ...`, `/cfood ...`, `/treats ...` | Aliases for `/customfoods`. |

| Permission | Default | Allows |
| --- | --- | --- |
| `tastytreats.command` | OP | Use `/customfoods`, `/customfoods list`, and `/customfoods menu` / `/customfoods gui`, and open the Tasty Treats menu. |
| `tastytreats.give` | OP | Use `/customfoods give` and `/customfoods armor`, and take items from the menu. Includes `tastytreats.command`. |

## Verification

- Built and tested on **Paper 26.2 build 135** with **Java 25**.
- The Maven build's **11 unit tests** pass: food and armor ids and aliases, lore values, 3-minute durations, armor totals (30 armor, 20 toughness, 1.0 knockback resistance), enchantment lists, the recipe keys/hints, menu slot layout, and title for every food and armor piece, plus the placeable flag, the per-slice Block of Cheese hunger/saturation values and lore, and the 7 bite model keys (and out-of-range errors). The cooking tests cover the 14 cooked dishes (names, hunger, saturation, effects, eat times, lore, including the SonionCooking roster), the 14 oven recipes (one per cooked dish, cook times, ingredients, hints), the Oven and Frying Pan item types and model ids (`foodpack:cook/oven`, `foodpack:cook/pan`), oven geometry (hitbox, display offsets, cooktop height 1.0, pan offset 1.5, facing yaw), and the cooking menu constants (27 slots, ingredient slots 11/12/20/21, flame 13, arrow 14, result 15, pan 22, Cook 23, Recipe Book 25, flame and arrow tile stages, progress bar, seconds text), plus the plain white titles of the three menus, the empty-slot and result tile ids (`slot`, `result`), the Recipe Book accent slots 28 and 34, and the two-layer item model keys `foodpack:page/<id>` and `foodpack:result/<id>`.
- A live-server test plugin ran **1502 checks with 0 failures** on Paper 26.2 build 135 (v1.5.0; the menu titles and tile ids in that run were the earlier dark-gray / 20-tile set, and the v1.6.0 warm-art change was not re-run on the live harness). The new checks cover the Oven and Frying Pan items (paper base, stack size 16, item models, names, lore, marker, aliases, round-trip), the 14 oven recipes (ids, dishes, cook times, ingredients, hints, lookups, ordering), the oven geometry (hitbox 0.9×1.0, facing yaw, display heights, cooktop height 1.0, pan offset 1.5), a live placed Oven with its displays in the world (positions, models, fixed billboard, centred transform, markers, yaw, persistence, pan attach/detach, sync re-creating removed displays), ingredient matching (exact counts; a plain cookie is rejected; genuine Block of Cheese and Burger are accepted), starting, finishing and taking every one of the 14 dishes, the busy rules, break drops (Oven, Pan, ingredients, finished dish; Creative drops nothing), the placement rule that refuses a solid block above the oven, Regeneration handover for the four regenerating dishes (Gourmet Meal, Seared Salmon, Chorus Crepe, Steak Dinner) when replaced, refreshed, or cleared, the 27-slot furnace-style cooking menu and the Recipe Book (plain dark-gray titles, 27-slot layout, frame/background/slot tiles, flame and arrow stages while idle, cooking and ready, furnace-icon Cook button, result slot, Recipe Book button, recipe loading lore), and the two-page Tasty Treats menu with the Oven and Pan buttons. The full run also covers item components, names, lore, stack size, custom data round-trip after serialization, the strict custom data gate for foods and armor (custom model data alone is ignored), all food attribute values and replacement, 3-minute expiry, logout/restart restore, extra current health kept across logout, expired-login health clamping, death cleanup, external Regeneration preservation, offline timers, armor base items, armor attribute modifiers and slot groups, all enchantments, the unbreakable component, the `foodpack:cheese` worn asset, full-set detection (missing piece, vanilla piece, wrong piece, and visuals-only piece all rejected), the set bonus apply, keep, renew, expire, and removal cycle (including no re-application while plenty of time remains), external Resistance or Fire Resistance preservation, and logout cleanup. It also checks all eleven recipes (keys, shape and ingredient lists, yields, exact Block of Cheese ingredient rejecting a plain cookie, a Burger, and Mozzarella Sticks while accepting a genuine block, results carrying the plugin marker, name, lore, model, food or armor components, and round-trip serialization), and the menu (54-slot chest, title text, tile models and hidden tooltips at every frame/background/accent slot, 45 tiles around 9 buttons, food and armor button slots, genuine button items, recipe and click lore). For the placeable Block of Cheese it checks that the item has no food or consumable component, keeps its marker, model, lore and 16 stack size, round-trips after serialization, and is the recipe result; that placement needs air above a solid block and refuses floating cells, solid cells, and an occupied cell; that placing creates one marked Interaction at the block centre (cake-sized hitbox 0.875×0.5, responsive, persistent) and one marked ItemDisplay half a block up (fixed billboard, centred transform, persistent) holding the paper `foodpack:cheese/bites_0` item; that each bite records the bite count, advances the display model through bite 0–6, applies the 3:00 effect, restores 2 hunger and 2.0 saturation (capped at 20), shows the slices-left action bar, works at full hunger and for a second player, and keeps one-slice-left entities until the last bite; that the last bite removes both entities with no drop and frees the cell; that breaking an untouched block drops one genuine Block of Cheese and a partly eaten block drops nothing; and that unmarked Interactions are ignored for eating and breaking. It also checks the Block of Cheese lore and effect values and the 7 bite model keys.
- A real **26.2 player connection** (automated bot) ran **240 end-to-end checks with 0 failures** on a live Paper 26.2 server (run for v1.3.0; the cooking update was not run through a bot). It opened the menu with `/customfoods`, `/customfoods menu`, `/customfoods gui`, `/food`, and `/treats`; checked the window type (`minecraft:generic_9x6`), 90 slots, the title `★ TASTY TREATS ★ | Menu` with its gold gradient, all 54 filled top slots with the right `foodpack:menu/<tile>` models and hidden tooltips, and every food and armor button's name, marker, model, recipe line, and click hints; clicked the border (nothing), shift-clicked Orange Juice (exactly 1), clicked each food (16 each, with Burger right-clicked), clicked each armor piece (1 genuine piece each), and closed the menu. In the live 2×2 crafting grid it crafted three Blocks of Cheese (3 honeycomb + 1 sugar each), 2 Grilled Cheese from bread plus a crafted block (so the exact ingredient matched a crafted Block of Cheese), and a Cheese Helmet from a diamond helmet plus two crafted blocks; it confirmed the crafted items keep their marker, model, stats, enchants, unbreakable flag, food values, 16 stack size, and lore, confirmed the ingredients are used up, ate a crafted Grilled Cheese and saw `Grilled Cheese active for 3:00!`, and confirmed that bread plus a plain cookie gives no result. For the placeable Block of Cheese it gave 5 blocks with `/customfoods give`, placed one by right-clicking the top of a flat grass block, and checked that one item was used, one `interaction` entity appeared at the block centre and one `item_display` entity half a block above, and the display carried the `foodpack:cheese/bites_0` item model. It right-clicked the placed cheese 7 times and checked the messages `Block of Cheese active for 3:00!` then `Block of Cheese refreshed for 3:00!`, the action bar `Block of Cheese: 6 slices left`, `5 slices left`, …, `1 slice left`, then `Block of Cheese eaten!`, the display model moving through `bites_1` … `bites_6`, both entities staying until the seventh slice, and the server sending entity-destroy packets for both on the last slice with no item drop. It then drained hunger with a Hunger effect and checked that one slice restored 2 hunger (6 → 8) and 2.0 saturation (0 → 2.0); attacked a partly eaten block and checked that both entities vanished with no drop; attacked a full block and checked that one item dropped and could be picked up as a Block of Cheese; tried to place a second cheese on the occupied cell and checked that nothing was used or spawned; gave itself dirt and checked that placing it into the cheese cell was refused (cheese stayed, dirt stayed in the inventory, the cell stayed air); and dug out the support block and checked that the cheese entities vanished and the Block of Cheese item dropped and could be picked up. It also re-checked `/customfoods list`, `/customfoods give`, `/customfoods armor`, and a clean server log. Bot checks from version 1.1.0 covered eating the hand-held foods (Block of Cheese became a placeable slice food in 1.3.0, so it is no longer eaten from the hand), logout/login restore with 24/28 HP kept, Regeneration healing, milk clearing effects, equipping all four armor pieces, **armor 30 / toughness 20 / knockback resistance 1.0**, **Resistance II and Fire Resistance**, a **20-damage mob attack reduced to 0.86 damage**, and removing the boots dropping the stats to 25 / 16 / 0.75 and removing the bonus effects. Two small paths in the menu handler were not exercised by the automated tests: the red permission message when a player lacks `tastytreats.give`, and the dropped-leftovers message when the inventory is full. They are verified by code review only.
- The resource pack was checked against the vanilla 26.2 client jar: item definition folder (`assets/minecraft/items/`), model folder, pack format 88, `minecraft:select` on `custom_model_data` for the cookie and the four diamond armor items, vanilla trim select preserved as the fallback, equipment asset (`assets/foodpack/equipment/cheese.json`), 19 item textures (16×16 SonionCooking sprites for the Burger and the 14 cooked dishes; 32×32 sprites for the other four classic foods and the Cheese Armor), 64×32 worn armor layers, and a 128×128 pack icon. The cookie select has 19 cases (5 classic foods + 14 cooked dishes), each with its own texture, model, and item definition. The Oven and Frying Pan add item definitions and models (`foodpack:cook/oven` and `foodpack:cook/pan`; the Frying Pan uses the 3D pan model as its item model), 8 block textures under `textures/block/cook/` (5 oven, 3 pan), and two valid block models (`oven.json` with 9 elements: full-block body, handle, two brackets, raised burner and four knobs; `pan.json` with 7 elements: floor, four walls and a two-part handle; JSON parsed and box bounds checked with Python). The 31 menu tiles (8 dark bevel borders, `bg`, `accent`, `slot`, `flame_0`–`flame_3`, `arrow_0`–`arrow_4`, `page_bg`, 8 `page_border_*`, `page_accent`, `result`) each have an item definition (`assets/foodpack/items/menu/`), a model, and a 16×16 texture. The pack also overrides `assets/minecraft/textures/gui/container/generic_54.png` (256×256 RGBA). The 26 page and 14 result two-layer models use valid `minecraft:item/generated` models with layers 0 and 1 resolving to real textures; every item-definition model reference exists in the pack or the 26.2 client jar, and the ring overlay has 84 opaque ring pixels with a transparent centre and corners. The old cookware files (`item/pan`, the old oven rim/bottom and pan floor/rim/wall textures) and the five removed dish sprites and models are not in the pack. The ZIP holds 331 files (191 JSON, 139 PNG, including 51 PNGs under `textures/gui/`), all 191 JSON files parse, and every JSON file in it is valid. The 12 rank badge textures (`assets/ranks/textures/font/*.png`) and `assets/ranks/font/ui.json` are included. The placed cheese block adds 7 item definitions (`assets/foodpack/items/cheese/bites_0.json` to `bites_6.json`) for `foodpack:block/cheese/bites_<n>`, 7 one-element block models (`assets/foodpack/models/block/cheese/`), and four 32×32 block textures. Every JSON file in the ZIP is valid.
- The Sonion UI and rank badges were tested as described in [What was checked for the Sonion UI](#what-was-checked-for-the-sonion-ui): MiniMessage parse of every config and groups string, live TAB 6.2.1 and TAB 6.3.0 + Paper 26.2 bot packet captures (fresh install, `/tab reload` and all 12 LuckPerms groups), glyph metrics and line widths, badge sizes and advances, HUD sprite sizes and slot alignment, inventory texture pixel masks and slot windows against the vanilla 26.2 textures, and pack ZIP contents.
- The resource pack and the menu were **not** opened in a graphical Minecraft client, so the rendered item sprites, the worn cheese armor, the 3D placed cheese block and its 7 bite stages, the resource-pack prompt, and the in-game menu look were not viewed in a real client. The placed cheese was checked through the server API (harness) and through the 26.2 player connection (bot: entity positions, `item_model` metadata for every bite stage, action bar packets, destroy packets, and drops); its 3D model positions and textures were reviewed with a generated texture sheet and model files, not in a game window. The Oven and Frying Pan 3D models, the placed pan and the cooking menus were also not viewed in a game window: the display scale, transform and culling behaviour were read from the 26.2 client jar bytecode (`Display.updateCulling` skips culling when width or height is 0, and `ItemDisplayRenderer` applies the display rotation and transform), the models and textures were checked with generated mock-ups ([Oven and Frying Pan cooking](#oven-and-frying-pan-cooking), [Menu GUI](#menu-gui), [Menu GUI (technical)](#menu-gui-1)), and the placed entities and menu contents were checked by the live-server harness. The menu art and the SonionCooking dish sprites, Oven model and Pan model are shown only as the generated mock-ups in [Oven and Frying Pan cooking](#oven-and-frying-pan-cooking), [Menu GUI](#menu-gui), [Menu GUI (technical)](#menu-gui-1), [Inventory GUIs (survival, creative and chest windows)](#inventory-guis-survival-creative-and-chest-windows) and `docs/recipe_book_preview.png`; the warm brown and cream Oven menu, Recipe Book, food menu, chest window and inventory textures were not viewed in a real client. The slot and label checks above are pixel checks of the pack files, not a game view. The layered item models behind page buttons and the result ring were checked structurally against the 26.2 model format and shown in the generated mock-ups, not in a real client. The automated player was a Mineflayer bot, not a normal game client. If the models do not appear, make sure the pack is enabled in game and is above other packs that edit cookies or diamond armor. Whether the client lists the recipes in its recipe book was not checked.

## Troubleshooting

- **Foods look like normal cookies, or Cheese Armor looks like normal diamond armor:** Enable the resource pack. If another pack changes cookies or diamond armor, move Tasty Treats above it.
- **The resource pack shows as incompatible:** Check that the client is Minecraft Java **26.2**. This pack declares format `88` only. Minecraft 26.3 uses format 97.1 and needs an updated pack header.
- **`/customfoods` is unknown:** Check that the plugin JAR is in `plugins/` and the server log shows `TastyTreats enabled`. Make sure you are on Paper 26.2 with Java 25.
- **Food shows the right model but has no lore or special effect:** Use `/customfoods give ...`. The resource pack only changes the model when `custom_model_data` matches. The plugin only treats a cookie as a custom food when the item has its `tastytreats:food` custom data marker, which `/customfoods give` adds. A cookie with only `custom_model_data` stays a normal vanilla cookie and gives no effect.
- **Cheese Armor shows the cheese model but has no extra stats or set bonus:** Use `/customfoods armor ...`. A diamond armor item with only `custom_model_data` is still a normal diamond piece to the plugin. Its stats and set bonus need the `tastytreats:armor` custom data marker that the command adds.
- **The full set bonus is missing:** Wear all four genuine pieces: Cheese Helmet, Cheese Chestplate, Cheese Leggings, and Cheese Boots. Wait 0.5 seconds. If another source is giving you a stronger Resistance or a longer Fire Resistance, the plugin keeps that effect instead of replacing it.
- **Effect disappeared:** You died, drank milk, took off part of the armor set, or 3 minutes passed. Eat the food again (or take another slice of placed cheese) to start a new 3:00 timer. Re-equip the full armor set to get the set bonus back within 0.5 seconds.
- **Block of Cheese cannot be eaten from the hand:** The Block of Cheese item is placeable, not hand food. Right-click the top face of a solid block to place it, then right-click the placed cheese to eat a slice.
- **Placed cheese is invisible or shows the wrong thing:** Enable the resource pack. The placed block is drawn by the pack's `foodpack:cheese/bites_0` … `bites_6` models on an item display. Eating and breaking still work without the pack.
- **A partly eaten cheese broke and dropped nothing:** Only an untouched placed cheese returns the Block of Cheese item, like cake. Finish the slices, or break it before taking the first slice.
- **Placed cheese disappeared on its own:** Its support block was broken or moved, a block, piston head, or liquid entered its cell, or an explosion reached it.
- **Cheese will not place:** Hold the Block of Cheese in your main hand, right-click the top face of a solid block with an empty air cell above it, and make sure no cheese is already there. Survival and Creative only.
- **Oven or Frying Pan items look like plain paper:** Enable the resource pack. The Oven item uses the `foodpack:cook/oven` model and the Frying Pan item uses the `foodpack:cook/pan` model. Crafting, placing and cooking still work without the pack.
- **The placed Oven or Pan is invisible:** Enable the resource pack. The placed Oven and Pan are drawn by the pack's `foodpack:cook/oven` and `foodpack:cook/pan` models on item displays. The click area and cooking work without the pack. Make sure no other pack overrides `assets/foodpack/` and put Tasty Treats above it.
- **Right-clicking the Oven says `Place a Frying Pan on the oven first...`:** Hold a Frying Pan and right-click the Oven to set it on top. Then right-click the Oven with an empty hand (or any other item) to open the cooking menu.
- **The Frying Pan will not come off the Oven:** Shift-right-click the Oven to take the pan back. The oven must be idle: wait until cooking ends and take the dish out of the result slot first.
- **The Recipe Book says `Missing: ...`:** Buy or craft the listed items and keep them in your inventory, then click the dish in the Recipe Book again. Custom ingredients (Block of Cheese, Burger, Fried Egg, Bacon, Grilled Cheese) must be genuine plugin items.
- **`That item is not used in any oven recipe.` or `Add the ingredients for an oven recipe first.`:** Only recipe ingredients go into the four ingredient slots. Open the Recipe Book to see the 14 recipes, or click a dish there to move its ingredients in from your inventory. Extra items do not count.
- **The placed Oven disappeared on its own:** Its support block was broken or moved, a block, piston head, or liquid entered its cell or the cell above it, or an explosion reached it. An Oven also cannot be placed with a block directly above it.
- **Menu frame shows plain paper:** Enable the resource pack. The border, background, accent, empty-slot, flame and progress-arrow tiles are drawn by the pack's `foodpack:menu/*` item models. The food, cookware, and armor buttons work without the pack. If the flame or arrow stays still, the resource pack is off or the server cannot refresh the open oven menu.
- **Menu says you do not have permission:** Give the player `tastytreats.give` to take items from the menu. Opening the menu needs `tastytreats.command`.
- **A recipe does not accept a cookie as cheese, or a recipe is missing:** Block of Cheese in the recipes must be a genuine plugin Block of Cheese. Craft it from 3 honeycomb and 1 sugar, or take it from the menu. The recipes are added when the plugin starts, so check the server log for the `TastyTreats enabled` line and for recipe warnings.
- **Sidebar, header/footer, tab list or nametag shows empty white boxes instead of the logo, icons, rank badge or sidebar panel:** The client has no glyph for those private-use code points. Check the ZIP you installed: the earlier pack (SHA-1 `f08b03b6384269b1dfff87cbdb8069a5c67c0694`) has a broken `assets/sonion/font/ui.json` for 26.2, so the `sonion:ui` font fails to load; a pack without `assets/ranks/` has no rank badges. Download the current ZIP (SHA-1 `d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66`), replace the old file, then press **F3+T** in game (or restart the client) to reload packs. Also make sure the pack is enabled and that no other pack overrides `assets/sonion/` or `assets/ranks/`. Without the pack the game draws boxes for the glyphs.
- **After copying `tab/config.yml` the sidebar and custom tab list are gone and everything looks default:** That is what TAB looks like when it did not load the config (the vanilla client tab list and no sidebar). Check the server console for `[TAB] Enabled` and for `[TAB]` errors. A YAML mistake anywhere in `plugins/TAB/config.yml` or `plugins/TAB/groups.yml` (bad indentation, a tab character, a missing quote) stops TAB from enabling. Put the files directly in `plugins/TAB/` (not a subfolder) with the exact names `config.yml` and `groups.yml`, then run `/tab reload` or restart. If you see an error, the console line above it names the file and the line. Tested on TAB 6.2.1 and 6.3.0: with both files in place, `/tab reload` printed `[TAB] Successfully reloaded` and the sidebar, header/footer, belowname and tab list names appeared at once. If TAB prints `[TAB] Enabled` and the sidebar is still missing: the scoreboard only shows for players that pass its `display-condition` (`%player-version-id%>=765` and `%bedrock%=false`), and `/sb` (TAB's scoreboard toggle, not remembered after relog with `remember-toggle-choice: false`) or another plugin's sidebar can hide it. Run `/tab debug <player>` to see what TAB resolved for that player.
- **Sidebar has no decorated panel (only the plain dark box):** The panel is painted by the sidebar title glyph `U+E01C` together with the negative-space glyphs. Check that `plugins/TAB/config.yml` has the shipped title `"<font:sonion:ui>\uE002\uE01C\uE003\uE000</font>"` and that the pack is the current ZIP (SHA-1 `d6655f966b6bad2da87ce9ee8b4eca4bbc6c2c66`), then reload packs with **F3+T** and run `/tab reload`. Without the pack the title shows white boxes where the three spaces and the panel glyph are.
- **Tab list names are plain (no rank badge):** TAB reads tab list names only from `plugins/TAB/groups.yml`. Copy [`tab/groups.yml`](tab/groups.yml) to `plugins/TAB/groups.yml` and run `/tab reload`. There is no `groups-snippet.yml` in `plugins/TAB/`: TAB creates `config.yml`, `groups.yml`, `animations.yml`, `messages.yml`, `playerdata.yml`, `skincache.yml` and `users.yml`. If a name is still plain, run `/tab debug <player>`; a group section with its own `tabprefix` overrides `_DEFAULT_` (the shipped file has sections for all 12 ranks). The sidebar, header and footer do not depend on `groups.yml`.
- **Every player shows MEMBER, or one player shows the wrong badge:** The badge comes from the player's LuckPerms primary group, and group ids are case-sensitive (`co_owner`, `head_developer`, `head_builder`). Check `/lp user <name> info` and set the group with `/lp user <name> parent set <rank>`. Groups not in `tab/groups.yml` and players with no LuckPerms group use `_DEFAULT_` (MEMBER). Run `/tab debug <name>` to see the group TAB resolved.
- **Chat still shows an old prefix, or shows two prefixes:** Badges do not use LuckPerms prefixes. Remove an old prefix with `/lp group <rank> meta removeprefix <priority> <old text>`, or replace it with the optional commands in [LuckPerms prefix commands](#luckperms-prefix-commands-optional-for-chat).
- **The sidebar stays, but the header/footer or tab list names change back after a TAB update:** Re-copy the two files from `tab/`; a TAB update can regenerate its default files in `plugins/TAB/`.
- **The hotbar still looks vanilla:** The pack is off, below another pack that changes `assets/minecraft/textures/gui/sprites/hud/`, or your client is not on 26.2. The hotbar sprites only override the matching 26.2 sprite files.
- **The survival or creative inventory still looks vanilla:** The pack is off, below another pack that changes `assets/minecraft/textures/gui/`, or your client is not on 26.2. Only the survival inventory (opened with E) and the creative inventory tabs are redesigned; chests, furnaces, the crafting table and other containers stay vanilla. If the title, "Crafting" or the search text is hard to read, another pack above Tasty Treats is probably overriding the same files.
- **A sidebar value shows `%ds_balance%` or `%rankup_rank%` as raw text:** Those placeholders need the same PlaceholderAPI expansion that your old scoreboard used. Check with `/papi parse me %ds_balance%`. The test server in this repository has no PlaceholderAPI, so it showed the raw placeholder text there; your live values are resolved by your server.
- **Sidebar looks wider or has an odd gap when a value is very long:** Right-aligned values use the 1.20.3+ `||` format, and the sidebar widens to fit the longest line. Long values such as a large balance or a long world name can make the box wider than the 129 px logo; the panel glyph is 133 px wide and stays centered in the wider box, so the client's plain dark box shows at the sides. Shorten the label or the value if needed.

## Repository layout

```text
resourcepack/                     Source resource pack: foodpack items/textures (including the 31 warm menu tiles), the warm generic_54.png chest window and themed container/creative inventory textures, Sonion font glyphs (assets/sonion/), rank badge font glyphs (assets/ranks/), HUD sprites (assets/minecraft/textures/gui/sprites/hud/), inventory GUIs (assets/minecraft/textures/gui/container/ and sprites/container/)
tab/config.yml                    Sonion MC TAB config (config-version 7, drop-in for plugins/TAB/config.yml)
tab/groups.yml                    Tab list and nametag prefixes (rank badge + player for all 12 LuckPerms groups), drop-in for plugins/TAB/groups.yml
plugin/                           Maven project for the Paper 26.2 plugin
tools/generate_art.py             Regenerates the SonionCooking dish sprites, placed Oven and Frying Pan models and textures, placed cheese block models and textures, warm brown, amber and cream menu tiles (dark and parchment frames, slots, result ring, flame, arrow), the page/result two-layer item models and UI icons, the generic_54.png chest window, worn armor layers, pack icon, Sonion font glyphs, rank badge glyphs (assets/ranks/), HUD sprites, inventory GUIs, and all preview images
tools/sonioncooking/              Source textures and models from the SonionCooking pack (16×16 food sprites, oven and pan models and textures) used by tools/generate_art.py
tools/fonts/                      Fonts used for the preview images (SIL OFL, licenses included)
docs/preview.png                  Preview image used for this README
docs/cooking_preview.png          Generated mock-up of the SonionCooking Oven with the Frying Pan, the 14 cooked dishes, and the cooking steps (not a game screenshot)
docs/cook_menu_preview.png        Generated mock-up of the 27-slot warm brown and cream furnace-style Oven menu while cooking and when ready (not a game screenshot)
docs/gui_preview.png              Generated mock-up of the two /customfoods menu pages with the warm brown, amber and cream page tiles (not a game screenshot)
docs/recipe_book_preview.png      Generated mock-up of the parchment Recipe Book page (not a game screenshot)
docs/sonion_scoreboard_preview.png  Generated mock-up of the Sonion sidebar (not a game screenshot)
docs/sonion_tablist_preview.png     Generated mock-up of the Sonion tab list header, rank badges, names and footer (not a game screenshot)
docs/rank_badges_preview.png        Generated mock-up of the 12 rank badges, a nametag and a tab list sample (not a game screenshot)
docs/sonion_hotbar_preview.png      Generated mock-up of the Sonion hotbar HUD (not a game screenshot)
docs/sonion_crosshair_preview.png   Generated mock-up of the crosshair attack indicator (not a game screenshot)
docs/sonion_inventory_preview.png  Generated mock-up of the warm cream, chocolate and orange survival and creative inventories (not a game screenshot)
dist/TastyTreats-ResourcePack-26.2.zip   Ready-to-use resource pack
dist/TastyTreats-Plugin-26.2.jar         Ready-to-use plugin
```

### Build from source

Use Java 25 and Maven 3.9+:

```bash
mvn -f plugin/pom.xml clean package
```

The plugin JAR is written to `plugin/target/TastyTreats-1.6.0.jar`. The Maven build also runs the unit tests.

To rebuild the item textures, the SonionCooking-based dish sprites, the placed Oven and Frying Pan models and textures, placed cheese block models and textures, warm brown and cream menu tiles, the generic_54.png chest window, worn armor layers, equipment asset, pack icon, Sonion font glyphs, rank badge glyphs, HUD sprites, inventory GUIs, and preview images (the generator reads the SonionCooking source files from `tools/sonioncooking/`):

```bash
python3 -m venv .venv
.venv/bin/pip install pillow
.venv/bin/python tools/generate_art.py
```

To rebuild the downloadable ZIP after changing the pack:

```bash
(cd resourcepack && zip -q -r -X ../dist/TastyTreats-ResourcePack-26.2.zip pack.mcmeta pack.png assets)
```
