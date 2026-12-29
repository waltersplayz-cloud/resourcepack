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
import net.kyori.adventure.text.minimessage.MiniMessage;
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
 * pack's {@code foodpack:menu/*} item models, so the chest looks like a cheese
 * board with a gold rind. The five foods sit in the top row of buttons and the
 * four Cheese Armor pieces sit in the row below. Each button shows its crafting
 * recipe and how to take it. {@link FoodMenuListener} handles the clicks.</p>
 */
public final class FoodMenu implements InventoryHolder {

    public static final int SIZE = 54;
    static final String PERMISSION_GIVE = "tastytreats.give";
    public static final Map<Integer, FoodType> FOOD_SLOTS = buildFoodSlots();
    public static final Map<Integer, CheeseArmorPiece> ARMOR_SLOTS = buildArmorSlots();
    public static final int ACCENT_A = 22;
    public static final int ACCENT_B = 40;

    private static final String MODEL_NAMESPACE = "foodpack";
    private static final Component TITLE = MiniMessage.miniMessage().deserialize(
        "<gradient:#FFE66D:#FFB52E:#FF8A1F><bold>★ TASTY TREATS ★</bold></gradient> <dark_gray>|</dark_gray> <#FFE9A8>Menu"
    );

    private final FoodService foodService;
    private final ArmorService armorService;
    private final RecipeService recipeService;
    private final Inventory inventory;

    public FoodMenu(FoodService foodService, ArmorService armorService, RecipeService recipeService) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.armorService = Objects.requireNonNull(armorService, "armorService");
        this.recipeService = Objects.requireNonNull(recipeService, "recipeService");
        this.inventory = Bukkit.createInventory(this, SIZE, TITLE);
        fill();
    }

    /** Builds a fresh menu for one player and opens it. */
    public static void open(Player player, FoodService foodService, ArmorService armorService, RecipeService recipeService) {
        Objects.requireNonNull(player, "player");
        FoodMenu menu = new FoodMenu(foodService, armorService, recipeService);
        player.openInventory(menu.inventory);
        player.playSound(player.getLocation(), "block.chest.open", 0.6F, 1.2F);
    }

    /** The coloured menu title. */
    public static Component title() {
        return TITLE;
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

    private void fill() {
        ItemStack background = tile("bg");
        for (int slot = 0; slot < SIZE; slot++) {
            inventory.setItem(slot, background);
        }

        inventory.setItem(0, tile("border_tl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(col, tile("border_t"));
        }
        inventory.setItem(8, tile("border_tr"));

        for (int row = 1; row <= 4; row++) {
            inventory.setItem(row * 9, tile("border_l"));
            inventory.setItem(row * 9 + 8, tile("border_r"));
        }

        inventory.setItem(45, tile("border_bl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(45 + col, tile("border_b"));
        }
        inventory.setItem(53, tile("border_br"));

        ItemStack accent = tile("accent");
        inventory.setItem(ACCENT_A, accent);
        inventory.setItem(ACCENT_B, accent);

        for (Map.Entry<Integer, FoodType> entry : FOOD_SLOTS.entrySet()) {
            inventory.setItem(entry.getKey(), foodButton(entry.getValue()));
        }
        for (Map.Entry<Integer, CheeseArmorPiece> entry : ARMOR_SLOTS.entrySet()) {
            inventory.setItem(entry.getKey(), armorButton(entry.getValue()));
        }
    }

    private ItemStack foodButton(FoodType type) {
        ItemStack button = foodService.createItem(type, 1);
        button.editMeta(meta -> {
            List<Component> lore = copyLore(meta.lore());
            lore.add(Component.empty());
            addCraftLine(lore, type.id());
            lore.add(hintLine("Click: ", "take a stack of 16"));
            lore.add(hintLine("Shift-click: ", "take 1"));
            meta.lore(lore);
        });
        return button;
    }

    private ItemStack armorButton(CheeseArmorPiece piece) {
        ItemStack button = armorService.createItem(piece);
        button.editMeta(meta -> {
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

    private static List<Component> copyLore(List<Component> existing) {
        return existing == null ? new ArrayList<>() : new ArrayList<>(existing);
    }

    private static Component hintLine(String label, String value) {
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

    private static Map<Integer, FoodType> buildFoodSlots() {
        FoodType[] foods = FoodType.values();
        if (foods.length > 5) {
            throw new IllegalStateException("The menu layout has room for at most 5 foods");
        }
        Map<Integer, FoodType> slots = new LinkedHashMap<>();
        for (int i = 0; i < foods.length; i++) {
            slots.put(11 + i, foods[i]);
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
