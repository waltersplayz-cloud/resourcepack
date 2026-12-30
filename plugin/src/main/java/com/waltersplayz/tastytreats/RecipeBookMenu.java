package com.waltersplayz.tastytreats;

import java.util.ArrayList;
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
 * The Oven's recipe book page: every oven recipe as a dish button that lists
 * its ingredients and cook time. Clicking a dish loads those ingredients from
 * the player's inventory into the oven and returns to the cooking menu. The
 * framed parchment page uses the same warm brown, amber and cream
 * {@code foodpack:menu/page_*} tiles as the food menu. Dish buttons use
 * two-layer page models, so each dish sits on the same page_bg tile as the page.
 */
public final class RecipeBookMenu implements InventoryHolder {

    public static final int SIZE = 54;
    public static final int BACK_SLOT = 40;
    public static final int ACCENT_A = 28;
    public static final int ACCENT_B = 34;
    /** Two rows of seven slots; one for each oven recipe. */
    public static final int[] RECIPE_SLOTS = {10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25};

    static final Component TITLE = Component.text("Recipe Book", NamedTextColor.WHITE)
        .decoration(TextDecoration.ITALIC, false);

    static {
        if (OvenRecipe.values().length > RECIPE_SLOTS.length) {
            throw new IllegalStateException("The recipe book has room for at most " + RECIPE_SLOTS.length + " recipes");
        }
    }

    private final Inventory inventory;
    private final Interaction oven;

    public RecipeBookMenu(FoodService foodService, Interaction oven) {
        Objects.requireNonNull(foodService, "foodService");
        this.oven = Objects.requireNonNull(oven, "oven");
        this.inventory = Bukkit.createInventory(this, SIZE, TITLE);
        fill(foodService);
    }

    /** The oven this recipe book belongs to. */
    public Interaction oven() {
        return oven;
    }

    /** Builds a fresh recipe book for one oven and opens it for the player. */
    public static RecipeBookMenu open(Player player, FoodService foodService, Interaction oven) {
        Objects.requireNonNull(player, "player");
        RecipeBookMenu book = new RecipeBookMenu(foodService, oven);
        player.openInventory(book.getInventory());
        player.playSound(player.getLocation(), "item.book.page_turn", 0.7F, 1.1F);
        return book;
    }

    /** The plain white recipe book title, readable on the dark chest frame. */
    public static Component title() {
        return TITLE;
    }

    @Override
    public Inventory getInventory() {
        return inventory;
    }

    /** The recipe shown at a slot, when the slot holds a recipe button. */
    public static OvenRecipe recipeAt(int slot) {
        for (int i = 0; i < RECIPE_SLOTS.length; i++) {
            if (RECIPE_SLOTS[i] == slot) {
                OvenRecipe[] recipes = OvenRecipe.values();
                return i < recipes.length ? recipes[i] : null;
            }
        }
        return null;
    }

    private void fill(FoodService foodService) {
        for (int slot = 0; slot < SIZE; slot++) {
            inventory.setItem(slot, FoodMenu.tile("page_bg"));
        }
        inventory.setItem(0, FoodMenu.tile("page_border_tl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(col, FoodMenu.tile("page_border_t"));
        }
        inventory.setItem(8, FoodMenu.tile("page_border_tr"));
        for (int row = 1; row <= 4; row++) {
            inventory.setItem(row * 9, FoodMenu.tile("page_border_l"));
            inventory.setItem(row * 9 + 8, FoodMenu.tile("page_border_r"));
        }
        inventory.setItem(45, FoodMenu.tile("page_border_bl"));
        for (int col = 1; col < 8; col++) {
            inventory.setItem(45 + col, FoodMenu.tile("page_border_b"));
        }
        inventory.setItem(53, FoodMenu.tile("page_border_br"));
        inventory.setItem(ACCENT_A, FoodMenu.tile("page_accent"));
        inventory.setItem(ACCENT_B, FoodMenu.tile("page_accent"));

        OvenRecipe[] recipes = OvenRecipe.values();
        for (int i = 0; i < recipes.length; i++) {
            inventory.setItem(RECIPE_SLOTS[i], recipeButton(foodService, recipes[i]));
        }

        ItemStack back = new ItemStack(Material.ARROW, 1);
        back.editMeta(meta -> {
            meta.setItemModel(FoodMenu.pageModel("nav_arrow"));
            meta.customName(Component.text("Back", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false));
            meta.lore(List.of(
                FoodMenu.hintLine("Click: ", "return to the oven"),
                Component.text("Recipe Book", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false)
            ));
        });
        inventory.setItem(BACK_SLOT, back);
    }

    private static ItemStack recipeButton(FoodService foodService, OvenRecipe recipe) {
        ItemStack button = foodService.createItem(recipe.dish(), 1);
        button.editMeta(meta -> {
            // Two-layer page model: the dish sits on the same page_bg tile as the page.
            meta.setItemModel(FoodMenu.pageModel(recipe.dish().id()));
            List<Component> lore = FoodMenu.copyLore(meta.lore());
            lore.add(Component.empty());
            lore.add(Component.text("Oven recipe", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false));
            for (OvenRecipe.Ingredient ingredient : recipe.ingredients()) {
                lore.add(Component.text(" • " + ingredient.text(), NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false));
            }
            long seconds = recipe.cookSeconds();
            lore.add(FoodMenu.hintLine("Cooks in: ", seconds + (seconds == 1L ? " second" : " seconds")));
            lore.add(FoodMenu.hintLine("Click: ", "load these ingredients from your inventory"));
            meta.lore(new ArrayList<>(lore));
        });
        return button;
    }
}
