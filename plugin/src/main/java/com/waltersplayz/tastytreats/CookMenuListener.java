package com.waltersplayz.tastytreats;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Sound;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.ClickType;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.PlayerInventory;

/**
 * Handles every click in the {@link CookMenu} and the {@link RecipeBookMenu}.
 *
 * <p>Clicks on the oven page are handled by this plugin so the station data
 * stored on the oven entity always matches what the menu shows: ingredient
 * slots accept only items that some oven recipe uses, the Cook button starts
 * the dish, and the result slot hands out the finished dish. Normal clicks in
 * the player's own inventory still work, so ingredients can be picked up and
 * put down; shift-clicking an ingredient moves it straight into the oven.</p>
 */
public final class CookMenuListener implements Listener {

    private final FoodService foodService;
    private final CookwareService cookwareService;
    private final OvenService ovenService;

    public CookMenuListener(FoodService foodService, CookwareService cookwareService, OvenService ovenService) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.cookwareService = Objects.requireNonNull(cookwareService, "cookwareService");
        this.ovenService = Objects.requireNonNull(ovenService, "ovenService");
    }

    @EventHandler
    public void onInventoryClick(InventoryClickEvent event) {
        Inventory top = event.getView().getTopInventory();
        Inventory clicked = event.getClickedInventory();
        if (top.getHolder() instanceof RecipeBookMenu book) {
            event.setCancelled(true);
            if (clicked == top && event.getWhoClicked() instanceof Player player) {
                handleRecipeBookClick(player, book, event.getRawSlot());
            }
            return;
        }
        if (!(top.getHolder() instanceof CookMenu menu)) {
            return;
        }
        // Clicking outside the window drops the cursor item, as usual.
        if (clicked == null) {
            return;
        }
        if (!(event.getWhoClicked() instanceof Player player)) {
            event.setCancelled(true);
            return;
        }
        if (clicked != top) {
            if (event.getClick() == ClickType.DOUBLE_CLICK) {
                event.setCancelled(true);
                return;
            }
            if (event.isShiftClick()) {
                event.setCancelled(true);
                shiftInsert(menu, player, event.getSlot());
            }
            // Normal clicks in the player's inventory stay vanilla.
            return;
        }
        event.setCancelled(true);
        int slot = event.getRawSlot();
        if (slot == CookMenu.RECIPE_BOOK_SLOT) {
            RecipeBookMenu.open(player, foodService, menu.oven());
            return;
        }
        int ingredient = CookMenu.ingredientIndex(slot);
        if (ingredient >= 0) {
            ingredientClick(menu, player, event, ingredient);
            return;
        }
        if (slot == CookMenu.RESULT_SLOT) {
            resultClick(menu, player, event);
            return;
        }
        if (slot == CookMenu.COOK_SLOT) {
            cookClick(menu, player);
        }
    }

    @EventHandler
    public void onInventoryDrag(InventoryDragEvent event) {
        if (event.getView().getTopInventory().getHolder() instanceof CookMenu
            || event.getView().getTopInventory().getHolder() instanceof RecipeBookMenu) {
            event.setCancelled(true);
        }
    }

    // ------------------------------------------------------------------
    // Recipe book page
    // ------------------------------------------------------------------

    private void handleRecipeBookClick(Player player, RecipeBookMenu book, int slot) {
        Interaction oven = book.oven();
        if (!ovenService.isOven(oven)) {
            return;
        }
        if (slot == RecipeBookMenu.BACK_SLOT) {
            ovenService.sync(oven);
            CookMenu.open(player, foodService, cookwareService, ovenService, oven);
            return;
        }
        OvenRecipe recipe = RecipeBookMenu.recipeAt(slot);
        if (recipe == null) {
            return;
        }
        loadIngredients(player, oven, recipe);
    }

    /**
     * Moves the ingredients of a recipe from the player's inventory into the
     * oven's ingredient slots, then opens the cooking menu. Reports what is
     * missing when the player does not have everything.
     */
    private void loadIngredients(Player player, Interaction oven, OvenRecipe recipe) {
        ovenService.sync(oven);
        if (ovenService.state(oven) != OvenService.State.IDLE) {
            player.sendActionBar(busyMessage(ovenService.state(oven)));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8F, 1.0F);
            return;
        }
        if (ovenService.isBusy(oven)) {
            player.sendActionBar(Component.text("Take the items out of the oven slots first.", NamedTextColor.RED));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8F, 1.0F);
            return;
        }
        List<OvenRecipe.Ingredient> ingredients = recipe.ingredients();
        PlayerInventory inventory = player.getInventory();
        int[] have = new int[ingredients.size()];
        for (int slot = 0; slot < 36; slot++) {
            ItemStack stack = inventory.getItem(slot);
            if (stack == null || stack.getType().isAir()) {
                continue;
            }
            for (int i = 0; i < ingredients.size(); i++) {
                if (ingredients.get(i).matches(stack, foodService)) {
                    have[i] += stack.getAmount();
                    break;
                }
            }
        }
        List<String> missing = new ArrayList<>();
        for (int i = 0; i < ingredients.size(); i++) {
            int lack = ingredients.get(i).count() - have[i];
            if (lack > 0) {
                missing.add(lack + "x " + ingredients.get(i).label());
            }
        }
        if (!missing.isEmpty()) {
            player.sendActionBar(Component.text("Missing: " + String.join(", ", missing), NamedTextColor.RED));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8F, 1.0F);
            return;
        }
        int[] need = new int[ingredients.size()];
        for (int i = 0; i < ingredients.size(); i++) {
            need[i] = ingredients.get(i).count();
        }
        for (int slot = 0; slot < 36 && remaining(need) > 0; slot++) {
            ItemStack stack = inventory.getItem(slot);
            if (stack == null || stack.getType().isAir()) {
                continue;
            }
            for (int i = 0; i < ingredients.size(); i++) {
                if (need[i] > 0 && ingredients.get(i).matches(stack, foodService)) {
                    int take = Math.min(need[i], stack.getAmount());
                    need[i] -= take;
                    if (stack.getAmount() - take <= 0) {
                        inventory.setItem(slot, null);
                    } else {
                        ItemStack left = stack.clone();
                        left.setAmount(stack.getAmount() - take);
                        inventory.setItem(slot, left);
                    }
                    break;
                }
            }
        }
        List<ItemStack> slots = new ArrayList<>();
        for (OvenRecipe.Ingredient ingredient : ingredients) {
            slots.add(ingredient.toStack(foodService));
        }
        ovenService.setIngredients(oven, slots);
        player.playSound(player.getLocation(), Sound.ENTITY_ITEM_PICKUP, 0.8F, 1.2F);
        CookMenu.open(player, foodService, cookwareService, ovenService, oven);
    }

    private static int remaining(int[] need) {
        int total = 0;
        for (int value : need) {
            total += value;
        }
        return total;
    }

    // ------------------------------------------------------------------
    // Cooking page
    // ------------------------------------------------------------------

    private void ingredientClick(CookMenu menu, Player player, InventoryClickEvent event, int index) {
        Interaction oven = menu.oven();
        if (!ovenService.isOven(oven)) {
            return;
        }
        OvenService.State state = ovenService.state(oven);
        if (state != OvenService.State.IDLE) {
            player.sendActionBar(busyMessage(state));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.7F, 1.0F);
            return;
        }
        List<ItemStack> slots = ovenService.ingredients(oven);
        ItemStack current = slots.get(index);
        boolean currentEmpty = current == null || current.getType().isAir();
        ItemStack cursor = event.getCursor();
        boolean cursorEmpty = cursor == null || cursor.getType().isAir();

        if (cursorEmpty) {
            if (currentEmpty) {
                return;
            }
            event.setCursor(current.clone());
            ovenService.setIngredient(oven, index, null);
            menu.refresh();
            return;
        }
        if (!OvenRecipe.isIngredient(cursor, foodService)) {
            player.sendActionBar(Component.text("That item is not used in any oven recipe.", NamedTextColor.RED));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.7F, 1.0F);
            return;
        }
        // Right-click puts one item in the slot; left-click puts the whole stack in.
        boolean single = event.getClick() == ClickType.RIGHT;
        if (currentEmpty) {
            ItemStack placed = cursor.clone();
            placed.setAmount(single ? 1 : cursor.getAmount());
            ovenService.setIngredient(oven, index, placed);
            if (single && cursor.getAmount() > 1) {
                ItemStack left = cursor.clone();
                left.setAmount(cursor.getAmount() - 1);
                event.setCursor(left);
            } else {
                event.setCursor(null);
            }
            menu.refresh();
            return;
        }
        if (!current.isSimilar(cursor)) {
            player.sendActionBar(Component.text("That slot already holds another ingredient.", NamedTextColor.RED));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.7F, 1.0F);
            return;
        }
        int max = Math.max(1, cursor.getMaxStackSize());
        int space = max - current.getAmount();
        if (space <= 0) {
            return;
        }
        int move = Math.min(space, single ? 1 : cursor.getAmount());
        ItemStack placed = current.clone();
        placed.setAmount(current.getAmount() + move);
        ovenService.setIngredient(oven, index, placed);
        ItemStack left = cursor.clone();
        left.setAmount(cursor.getAmount() - move);
        event.setCursor(left.getAmount() <= 0 ? null : left);
        menu.refresh();
    }

    private void resultClick(CookMenu menu, Player player, InventoryClickEvent event) {
        Interaction oven = menu.oven();
        if (ovenService.state(oven) != OvenService.State.DONE) {
            return;
        }
        ItemStack cursor = event.getCursor();
        if (cursor != null && !cursor.getType().isAir()) {
            player.sendActionBar(Component.text("Put down the item on your cursor first.", NamedTextColor.RED));
            return;
        }
        ItemStack dish = ovenService.takeResult(oven);
        if (dish.getType().isAir()) {
            menu.refresh();
            return;
        }
        event.setCursor(dish);
        menu.refresh();
        player.playSound(player.getLocation(), Sound.ENTITY_ITEM_PICKUP, 0.8F, 1.2F);
    }

    private void cookClick(CookMenu menu, Player player) {
        Interaction oven = menu.oven();
        if (!ovenService.isOven(oven)) {
            return;
        }
        switch (ovenService.state(oven)) {
            case IDLE -> {
                if (!ovenService.startCooking(oven)) {
                    player.sendActionBar(Component.text("Add the ingredients for an oven recipe first.", NamedTextColor.GOLD));
                }
            }
            case COOKING -> player.sendActionBar(Component.text("Still cooking: " + CookMenu.secondsLeft(ovenService.remainingMillis(oven)) + ".", NamedTextColor.GOLD));
            case DONE -> player.sendActionBar(Component.text("Take the dish out of the result slot.", NamedTextColor.GOLD));
        }
        menu.refresh();
    }

    /** Shift-click in the player's inventory: moves the clicked stack into the oven's ingredient slots. */
    private void shiftInsert(CookMenu menu, Player player, int playerSlot) {
        Interaction oven = menu.oven();
        if (!ovenService.isOven(oven)) {
            return;
        }
        if (playerSlot < 0 || playerSlot >= 36) {
            return;
        }
        OvenService.State state = ovenService.state(oven);
        if (state != OvenService.State.IDLE) {
            player.sendActionBar(busyMessage(state));
            return;
        }
        PlayerInventory inventory = player.getInventory();
        ItemStack source = inventory.getItem(playerSlot);
        if (source == null || source.getType().isAir()) {
            return;
        }
        if (!OvenRecipe.isIngredient(source, foodService)) {
            player.sendActionBar(Component.text("That item is not used in any oven recipe.", NamedTextColor.RED));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.7F, 1.0F);
            return;
        }
        List<ItemStack> slots = ovenService.ingredients(oven);
        ItemStack remaining = source.clone();
        int max = Math.max(1, remaining.getMaxStackSize());
        for (int i = 0; i < slots.size() && remaining.getAmount() > 0; i++) {
            ItemStack slotStack = slots.get(i);
            if (slotStack == null || slotStack.getType().isAir() || !slotStack.isSimilar(remaining)) {
                continue;
            }
            int move = Math.min(max - slotStack.getAmount(), remaining.getAmount());
            if (move > 0) {
                ItemStack merged = slotStack.clone();
                merged.setAmount(slotStack.getAmount() + move);
                slots.set(i, merged);
                remaining.setAmount(remaining.getAmount() - move);
            }
        }
        for (int i = 0; i < slots.size() && remaining.getAmount() > 0; i++) {
            ItemStack slotStack = slots.get(i);
            if (slotStack != null && !slotStack.getType().isAir()) {
                continue;
            }
            int move = Math.min(max, remaining.getAmount());
            ItemStack placed = remaining.clone();
            placed.setAmount(move);
            slots.set(i, placed);
            remaining.setAmount(remaining.getAmount() - move);
        }
        if (remaining.getAmount() == source.getAmount()) {
            return;
        }
        ovenService.setIngredients(oven, slots);
        inventory.setItem(playerSlot, remaining.getAmount() <= 0 ? null : remaining);
        menu.refresh();
    }

    static Component busyMessage(OvenService.State state) {
        return switch (state) {
            case COOKING -> Component.text("The oven is busy cooking.", NamedTextColor.GOLD);
            case DONE -> Component.text("Take the dish out of the result slot first.", NamedTextColor.GOLD);
            case IDLE -> Component.text("The oven is busy.", NamedTextColor.GOLD);
        };
    }
}
