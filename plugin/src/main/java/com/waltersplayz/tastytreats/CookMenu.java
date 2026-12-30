package com.waltersplayz.tastytreats;

import java.util.List;
import java.util.Objects;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.Player;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;

/**
 * The 27-slot, furnace-shaped cooking menu that opens when a player
 * right-clicks an Oven with a Frying Pan on top.
 *
 * <p>The frame uses the resource pack's warm brown, amber and cream
 * {@code foodpack:menu/*} tiles. Real buttons and items sit in the chest's own
 * dark, orange-rimmed slots, so their background matches the UI. The layout
 * follows a vanilla furnace: four ingredient slots sit in a
 * 2×2 grid on the left, the flame tile sits above the pan slot, the progress
 * arrow points right to the result slot, and the Cook button sits below the
 * arrow. The Recipe Book button is in the bottom-right corner. The Cook button
 * shows what will cook when the ingredients match a recipe, the flame and
 * arrow tiles fill while the oven is cooking, and the result slot holds the
 * finished dish. {@link CookMenuListener} handles every click.</p>
 */
public final class CookMenu implements InventoryHolder {

    public static final int SIZE = 27;
    public static final int[] INGREDIENT_SLOTS = {11, 12, 20, 21};
    public static final int FLAME_SLOT = 13;
    public static final int ARROW_SLOT = 14;
    public static final int RESULT_SLOT = 15;
    public static final int PAN_SLOT = 22;
    public static final int COOK_SLOT = 23;
    public static final int RECIPE_BOOK_SLOT = 25;
    public static final int COOK_BARS = 10;
    public static final String EMPTY_TILE = "slot";
    public static final String RESULT_TILE = "result";

    static final Component TITLE = Component.text("Oven", NamedTextColor.WHITE)
        .decoration(TextDecoration.ITALIC, false);

    private final FoodService foodService;
    private final CookwareService cookwareService;
    private final OvenService ovenService;
    private final Interaction oven;
    private final Inventory inventory;

    public CookMenu(FoodService foodService, CookwareService cookwareService, OvenService ovenService, Interaction oven) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.cookwareService = Objects.requireNonNull(cookwareService, "cookwareService");
        this.ovenService = Objects.requireNonNull(ovenService, "ovenService");
        this.oven = Objects.requireNonNull(oven, "oven");
        this.inventory = Bukkit.createInventory(this, SIZE, TITLE);
        fillFrame();
        refresh();
    }

    /** Builds a fresh cooking menu for one oven and opens it for the player. */
    public static CookMenu open(Player player, FoodService foodService, CookwareService cookwareService, OvenService ovenService, Interaction oven) {
        Objects.requireNonNull(player, "player");
        CookMenu menu = new CookMenu(foodService, cookwareService, ovenService, oven);
        player.openInventory(menu.inventory);
        player.playSound(player.getLocation(), "block.furnace.fire_crackle", 0.6F, 1.0F);
        return menu;
    }

    /** The plain white menu title, readable on the dark chest frame. */
    public static Component title() {
        return TITLE;
    }

    @Override
    public Inventory getInventory() {
        return inventory;
    }

    /** The oven this menu belongs to. */
    public Interaction oven() {
        return oven;
    }

    FoodService foodService() {
        return foodService;
    }

    OvenService ovenService() {
        return ovenService;
    }

    /** True when the clicked slot is one of the four ingredient slots. */
    public static int ingredientIndex(int slot) {
        for (int i = 0; i < INGREDIENT_SLOTS.length; i++) {
            if (INGREDIENT_SLOTS[i] == slot) {
                return i;
            }
        }
        return -1;
    }

    /**
     * The flame tile for a state and progress percentage: unlit when idle, and
     * growing from stage 1 to stage 3 as the dish cooks or becomes ready.
     */
    public static String flameTile(int percent, OvenService.State state) {
        Objects.requireNonNull(state, "state");
        return switch (state) {
            case IDLE -> "flame_0";
            case DONE -> "flame_3";
            case COOKING -> "flame_" + Math.min(3, 1 + clampPercent(percent) * 3 / 100);
        };
    }

    /**
     * The progress arrow tile for a state and progress percentage: empty when
     * idle, filled in four steps while cooking, and full when the dish is ready.
     */
    public static String arrowTile(int percent, OvenService.State state) {
        Objects.requireNonNull(state, "state");
        return switch (state) {
            case IDLE -> "arrow_0";
            case DONE -> "arrow_4";
            case COOKING -> "arrow_" + Math.min(3, clampPercent(percent) * 4 / 100);
        };
    }

    private static int clampPercent(int percent) {
        return Math.max(0, Math.min(100, percent));
    }

    private void fillFrame() {
        for (int slot = 0; slot < SIZE; slot++) {
            inventory.setItem(slot, FoodMenu.tile("bg"));
        }
        inventory.setItem(0, FoodMenu.tile("border_tl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(col, FoodMenu.tile("border_t"));
        }
        inventory.setItem(8, FoodMenu.tile("border_tr"));
        inventory.setItem(9, FoodMenu.tile("border_l"));
        inventory.setItem(17, FoodMenu.tile("border_r"));
        inventory.setItem(18, FoodMenu.tile("border_bl"));
        inventory.setItem(26, FoodMenu.tile("border_br"));
        inventory.setItem(FLAME_SLOT, FoodMenu.tile("flame_0"));
        inventory.setItem(ARROW_SLOT, FoodMenu.tile("arrow_0"));
        inventory.setItem(RESULT_SLOT, FoodMenu.tile(RESULT_TILE));
        inventory.setItem(PAN_SLOT, panInfoItem());
        inventory.setItem(RECIPE_BOOK_SLOT, recipeBookButton());
    }

    /** Redraws the ingredient slots, flames, arrow, result slot and Cook button from the oven state. */
    public void refresh() {
        if (!ovenService.isOven(oven)) {
            return;
        }
        OvenService.State state = ovenService.state(oven);
        int percent = ovenService.progressPercent(oven);
        List<ItemStack> slots = ovenService.ingredients(oven);
        for (int i = 0; i < INGREDIENT_SLOTS.length; i++) {
            ItemStack stack = i < slots.size() ? slots.get(i) : null;
            inventory.setItem(INGREDIENT_SLOTS[i], stack == null || stack.getType().isAir() ? FoodMenu.tile(EMPTY_TILE) : stack);
        }
        inventory.setItem(FLAME_SLOT, FoodMenu.tile(flameTile(percent, state)));
        inventory.setItem(ARROW_SLOT, FoodMenu.tile(arrowTile(percent, state)));
        OvenRecipe recipe = ovenService.recipeOf(oven).orElse(null);
        if (state == OvenService.State.DONE && recipe != null) {
            // Display-only two-layer model: the dish sits inside the gold result ring. Taking
            // the result calls OvenService.takeResult, which returns a fresh plain dish item.
            ItemStack result = foodService.createItem(recipe.dish(), 1);
            result.editMeta(meta -> meta.setItemModel(FoodMenu.resultModel(recipe.dish().id())));
            inventory.setItem(RESULT_SLOT, result);
            inventory.setItem(COOK_SLOT, doneButton(recipe));
        } else if (state == OvenService.State.COOKING && recipe != null) {
            inventory.setItem(RESULT_SLOT, FoodMenu.tile(RESULT_TILE));
            inventory.setItem(COOK_SLOT, cookingButton(recipe, percent, ovenService.remainingMillis(oven)));
        } else {
            inventory.setItem(RESULT_SLOT, FoodMenu.tile(RESULT_TILE));
            OvenRecipe match = ovenService.matchingRecipe(oven).orElse(null);
            inventory.setItem(COOK_SLOT, match != null ? readyButton(match) : idleButton());
        }
    }

    /** The progress bar text for a percentage, for example {@code ■■■■□□□□□□ 40%}. */
    public static String progressBar(int percent) {
        int clamped = clampPercent(percent);
        int filled = Math.min(COOK_BARS, Math.round(clamped * COOK_BARS / 100.0F));
        return "■".repeat(filled) + "□".repeat(COOK_BARS - filled) + " " + clamped + "%";
    }

    /** "3s left", "1 second left", rounded up to whole seconds. */
    public static String secondsLeft(long remainingMillis) {
        long seconds = Math.max(0L, (remainingMillis + 999L) / 1000L);
        return seconds + (seconds == 1L ? " second left" : " seconds left");
    }

    private static ItemStack button(Material material, Component name, List<Component> lore) {
        ItemStack item = new ItemStack(material, 1);
        item.editMeta(meta -> {
            meta.customName(name.decoration(TextDecoration.ITALIC, false));
            meta.lore(lore);
        });
        return item;
    }

    private static Component line(String text, NamedTextColor color) {
        return Component.text(text, color).decoration(TextDecoration.ITALIC, false);
    }

    ItemStack idleButton() {
        return button(Material.FURNACE, line("Cook", NamedTextColor.GRAY), List.of(
            line("Put ingredients in the 4 slots on the left.", NamedTextColor.WHITE),
            line("When they match a recipe, click here to cook.", NamedTextColor.GRAY),
            line("Open the Recipe Book to see all 14 recipes.", NamedTextColor.DARK_GRAY)
                .decoration(TextDecoration.ITALIC, true)
        ));
    }

    ItemStack readyButton(OvenRecipe recipe) {
        Component name = Component.text("Cook: ", NamedTextColor.GOLD).append(recipe.dish().displayNameComponent());
        long seconds = recipe.cookSeconds();
        return button(Material.FURNACE, name, List.of(
            line("Click to start cooking.", NamedTextColor.GREEN),
            line("Takes " + seconds + (seconds == 1L ? " second" : " seconds") + " in the pan.", NamedTextColor.GRAY),
            line("Makes 1x " + recipe.dish().displayName() + ".", NamedTextColor.WHITE)
        ));
    }

    ItemStack cookingButton(OvenRecipe recipe, int percent, long remainingMillis) {
        Component name = Component.text("Cooking ", NamedTextColor.GOLD)
            .append(recipe.dish().displayNameComponent())
            .append(Component.text("...", NamedTextColor.GOLD));
        return button(Material.FURNACE, name, List.of(
            Component.text(progressBar(percent), NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false),
            line(secondsLeft(remainingMillis), NamedTextColor.WHITE),
            line("You can close the menu: the oven keeps cooking.", NamedTextColor.DARK_GRAY)
                .decoration(TextDecoration.ITALIC, true)
        ));
    }

    ItemStack doneButton(OvenRecipe recipe) {
        Component name = Component.text(recipe.dish().displayName(), recipe.dish().color())
            .append(Component.text(" is ready!", NamedTextColor.GREEN));
        return button(Material.FURNACE, name, List.of(
            line("Click the result slot to take it.", NamedTextColor.WHITE),
            line("The pan stays hot for the next dish.", NamedTextColor.GRAY)
        ));
    }

    ItemStack panInfoItem() {
        return cookwareService.createItem(CookwareType.PAN, 1);
    }

    ItemStack recipeBookButton() {
        return button(Material.KNOWLEDGE_BOOK, line("Recipe Book", NamedTextColor.GOLD), List.of(
            line("All 14 oven recipes with ingredients and cook times.", NamedTextColor.WHITE),
            FoodMenu.hintLine("Click: ", "open the Recipe Book")
        ));
    }
}
