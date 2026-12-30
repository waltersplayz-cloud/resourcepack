package com.waltersplayz.tastytreats;

import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.entity.Player;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;

/**
 * Builds the custom 54-slot chest menu that {@code /customfoods} opens.
 *
 * <p>The frame and background are drawn with paper items that use the resource
 * pack's warm brown, amber and cream {@code foodpack:menu/page_*} item models,
 * so the chest has a framed parchment page look. Food, armor, cookware and
 * arrow buttons use two-layer {@code foodpack:page/<id>} models that draw the
 * page_bg tile behind the icon, so each button cell matches the page.
 * There are two pages:</p>
 * <ul>
 *   <li><b>Main page:</b> the five classic foods in the top row, the four
 *       Cheese Armor pieces in the row below, and an arrow button to the
 *       Cooked Dishes page.</li>
 *   <li><b>Cooked Dishes page:</b> the 14 oven dishes in two rows, the Oven and
 *       the Frying Pan below them, and an arrow button back to the main
 *       page.</li>
 * </ul>
 * <p>Each button shows its recipe and how to take it. {@link FoodMenuListener}
 * handles the clicks.</p>
 */
public final class FoodMenu implements InventoryHolder {

    public static final int SIZE = 54;
    static final String PERMISSION_GIVE = "tastytreats.give";
    /** The two pages of the menu. */
    public enum Page {
        MAIN,
        COOKED
    }

    public static final int CLASSIC_FOOD_COUNT = 5;
    public static final int COOKED_FOOD_COUNT = 14;
    private static final int[] COOKED_POSITIONS = {10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25};
    public static final Map<Integer, FoodType> FOOD_SLOTS = buildClassicSlots();
    public static final Map<Integer, CheeseArmorPiece> ARMOR_SLOTS = buildArmorSlots();
    public static final Map<Integer, FoodType> COOKED_SLOTS = buildCookedSlots();
    public static final int OVEN_SLOT = 30;
    public static final int PAN_SLOT = 32;
    public static final int NAV_NEXT_SLOT = 40;
    public static final int NAV_BACK_SLOT = 40;
    public static final int ACCENT_A = 22;
    public static final int ACCENT_B = 28;
    public static final int ACCENT_C = 34;

    private static final String MODEL_NAMESPACE = "foodpack";
    private static final Component TITLE = Component.text("Tasty Treats", NamedTextColor.WHITE)
        .decoration(TextDecoration.ITALIC, false);

    private final FoodService foodService;
    private final ArmorService armorService;
    private final RecipeService recipeService;
    private final CookwareService cookwareService;
    private final Page page;
    private final Inventory inventory;

    public FoodMenu(FoodService foodService, ArmorService armorService, RecipeService recipeService, CookwareService cookwareService, Page page) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.armorService = Objects.requireNonNull(armorService, "armorService");
        this.recipeService = Objects.requireNonNull(recipeService, "recipeService");
        this.cookwareService = Objects.requireNonNull(cookwareService, "cookwareService");
        this.page = Objects.requireNonNull(page, "page");
        this.inventory = Bukkit.createInventory(this, SIZE, TITLE);
        fill();
    }

    /** Builds a fresh main page for one player and opens it. */
    public static void open(Player player, FoodService foodService, ArmorService armorService, RecipeService recipeService, CookwareService cookwareService) {
        open(player, foodService, armorService, recipeService, cookwareService, Page.MAIN);
    }

    /** Builds a fresh menu page for one player and opens it. */
    public static void open(Player player, FoodService foodService, ArmorService armorService, RecipeService recipeService, CookwareService cookwareService, Page page) {
        Objects.requireNonNull(player, "player");
        FoodMenu menu = new FoodMenu(foodService, armorService, recipeService, cookwareService, page);
        player.openInventory(menu.inventory);
        player.playSound(player.getLocation(), "block.chest.open", 0.6F, 1.2F);
    }

    /** The plain white menu title, readable on the dark chest frame. */
    public static Component title() {
        return TITLE;
    }

    /**
     * Item model for a parchment-page button: the two-layer model draws the
     * page_bg tile behind the icon, so the item cell matches the page.
     */
    static NamespacedKey pageModel(String itemId) {
        return Objects.requireNonNull(
            NamespacedKey.fromString(MODEL_NAMESPACE + ":page/" + itemId),
            "page model for " + itemId
        );
    }

    /** Item model for a finished dish shown inside the gold result ring. */
    static NamespacedKey resultModel(String dishId) {
        return Objects.requireNonNull(
            NamespacedKey.fromString(MODEL_NAMESPACE + ":result/" + dishId),
            "result model for " + dishId
        );
    }

    @Override
    public Inventory getInventory() {
        return inventory;
    }

    FoodService foodService() {
        return foodService;
    }

    ArmorService armorService() {
        return armorService;
    }

    RecipeService recipeService() {
        return recipeService;
    }

    CookwareService cookwareService() {
        return cookwareService;
    }

    /** The page this menu shows. */
    public Page page() {
        return page;
    }

    private void fill() {
        for (int slot = 0; slot < SIZE; slot++) {
            inventory.setItem(slot, tile("page_bg"));
        }

        inventory.setItem(0, tile("page_border_tl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(col, tile("page_border_t"));
        }
        inventory.setItem(8, tile("page_border_tr"));

        for (int row = 1; row <= 4; row++) {
            inventory.setItem(row * 9, tile("page_border_l"));
            inventory.setItem(row * 9 + 8, tile("page_border_r"));
        }

        inventory.setItem(45, tile("page_border_bl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(45 + col, tile("page_border_b"));
        }
        inventory.setItem(53, tile("page_border_br"));

        if (page == Page.MAIN) {
            inventory.setItem(ACCENT_A, tile("page_accent"));
            for (Map.Entry<Integer, FoodType> entry : FOOD_SLOTS.entrySet()) {
                inventory.setItem(entry.getKey(), foodButton(entry.getValue()));
            }
            for (Map.Entry<Integer, CheeseArmorPiece> entry : ARMOR_SLOTS.entrySet()) {
                inventory.setItem(entry.getKey(), armorButton(entry.getValue()));
            }
            inventory.setItem(NAV_NEXT_SLOT, navButton("Cooked Dishes", "14 oven dishes, the Oven and the Frying Pan", "next page"));
        } else {
            inventory.setItem(ACCENT_B, tile("page_accent"));
            inventory.setItem(ACCENT_C, tile("page_accent"));
            for (Map.Entry<Integer, FoodType> entry : COOKED_SLOTS.entrySet()) {
                inventory.setItem(entry.getKey(), cookedButton(entry.getValue()));
            }
            inventory.setItem(OVEN_SLOT, cookwareButton(CookwareType.OVEN));
            inventory.setItem(PAN_SLOT, cookwareButton(CookwareType.PAN));
            inventory.setItem(NAV_BACK_SLOT, navButton("Back to Foods", "The classic foods and the Cheese Armor", "previous page"));
        }
    }

    private ItemStack navButton(String name, String description, String clickHint) {
        ItemStack button = new ItemStack(Material.ARROW, 1);
        button.editMeta(meta -> {
            meta.setItemModel(pageModel("nav_arrow"));
            meta.customName(Component.text(name, NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false));
            meta.lore(List.of(
                Component.text(description + ".", NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false),
                hintLine("Click: ", clickHint)
            ));
        });
        return button;
    }

    private ItemStack foodButton(FoodType type) {
        ItemStack button = foodService.createItem(type, 1);
        button.editMeta(meta -> {
            meta.setItemModel(pageModel(type.id()));
            List<Component> lore = copyLore(meta.lore());
            lore.add(Component.empty());
            addCraftLine(lore, type.id());
            lore.add(hintLine("Click: ", "take a stack of 16"));
            lore.add(hintLine("Shift-click: ", "take 1"));
            meta.lore(lore);
        });
        return button;
    }

    private ItemStack cookedButton(FoodType type) {
        ItemStack button = foodService.createItem(type, 1);
        OvenRecipe recipe = OvenRecipe.forDish(type).orElse(null);
        button.editMeta(meta -> {
            meta.setItemModel(pageModel(type.id()));
            List<Component> lore = copyLore(meta.lore());
            lore.add(Component.empty());
            if (recipe != null) {
                lore.add(hintLine("Oven: ", recipe.recipeLine()));
            }
            lore.add(hintLine("Click: ", "take a stack of 16"));
            lore.add(hintLine("Shift-click: ", "take 1"));
            meta.lore(lore);
        });
        return button;
    }

    private ItemStack cookwareButton(CookwareType type) {
        ItemStack button = cookwareService.createItem(type, 1);
        button.editMeta(meta -> {
            meta.setItemModel(pageModel(type.id()));
            List<Component> lore = copyLore(meta.lore());
            lore.add(Component.empty());
            addCraftLine(lore, type.id());
            lore.add(hintLine("Click: ", "take one"));
            meta.lore(lore);
        });
        return button;
    }

    private ItemStack armorButton(CheeseArmorPiece piece) {
        ItemStack button = armorService.createItem(piece);
        button.editMeta(meta -> {
            meta.setItemModel(pageModel(piece.id()));
            List<Component> lore = copyLore(meta.lore());
            lore.add(Component.empty());
            addCraftLine(lore, piece.id());
            lore.add(hintLine("Click: ", "take this piece"));
            meta.lore(lore);
        });
        return button;
    }

    private void addCraftLine(List<Component> lore, String itemId) {
        String hint = recipeService.hintFor(itemId);
        if (hint != null) {
            lore.add(hintLine("Craft: ", hint));
        }
    }

    static List<Component> copyLore(List<Component> existing) {
        return existing == null ? new ArrayList<>() : new ArrayList<>(existing);
    }

    static Component hintLine(String label, String value) {
        return Component.text(label, NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false)
            .append(Component.text(value, NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false));
    }

    /** A decoration tile that is drawn by the resource pack and shows no tooltip. */
    static ItemStack tile(String tileId) {
        ItemStack item = new ItemStack(Material.PAPER);
        NamespacedKey model = Objects.requireNonNull(
            NamespacedKey.fromString(MODEL_NAMESPACE + ":menu/" + tileId),
            "item model for menu tile " + tileId
        );
        item.editMeta(meta -> {
            meta.setItemModel(model);
            meta.setHideTooltip(true);
        });
        return item;
    }

    private static Map<Integer, FoodType> buildClassicSlots() {
        FoodType[] foods = FoodType.values();
        if (foods.length != CLASSIC_FOOD_COUNT + COOKED_FOOD_COUNT) {
            throw new IllegalStateException("The menu expects " + (CLASSIC_FOOD_COUNT + COOKED_FOOD_COUNT) + " foods, found " + foods.length);
        }
        Map<Integer, FoodType> slots = new LinkedHashMap<>();
        for (int i = 0; i < CLASSIC_FOOD_COUNT; i++) {
            slots.put(11 + i, foods[i]);
        }
        return Collections.unmodifiableMap(slots);
    }

    private static Map<Integer, FoodType> buildCookedSlots() {
        FoodType[] foods = FoodType.values();
        Map<Integer, FoodType> slots = new LinkedHashMap<>();
        for (int i = 0; i < COOKED_FOOD_COUNT; i++) {
            slots.put(COOKED_POSITIONS[i], foods[CLASSIC_FOOD_COUNT + i]);
        }
        return Collections.unmodifiableMap(slots);
    }

    private static Map<Integer, CheeseArmorPiece> buildArmorSlots() {
        CheeseArmorPiece[] pieces = CheeseArmorPiece.values();
        if (pieces.length != 4) {
            throw new IllegalStateException("The menu layout expects exactly 4 armor pieces");
        }
        int[] armorSlots = {28, 30, 32, 34};
        Map<Integer, CheeseArmorPiece> slots = new LinkedHashMap<>();
        for (int i = 0; i < pieces.length; i++) {
            slots.put(armorSlots[i], pieces[i]);
        }
        return Collections.unmodifiableMap(slots);
    }
}
