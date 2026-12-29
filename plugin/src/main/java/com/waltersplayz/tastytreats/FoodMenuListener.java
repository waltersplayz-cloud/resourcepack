package com.waltersplayz.tastytreats;

import java.util.Map;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextColor;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.ItemStack;

/**
 * Handles clicks in the {@link FoodMenu}. The menu is read-only, so every click
 * is cancelled; clicking a food button hands out a full stack (16), and
 * shift-clicking hands out a single item. Clicking an armor button hands out
 * that piece. Nothing can be placed into or taken out of the menu slots.
 */
public final class FoodMenuListener implements Listener {

    @EventHandler
    public void onInventoryClick(InventoryClickEvent event) {
        Inventory top = event.getView().getTopInventory();
        if (!(top.getHolder() instanceof FoodMenu menu)) {
            return;
        }
        event.setCancelled(true);
        if (!(event.getWhoClicked() instanceof Player player)) {
            return;
        }
        if (event.getClickedInventory() != top) {
            return;
        }
        int slot = event.getRawSlot();
        FoodType food = FoodMenu.FOOD_SLOTS.get(slot);
        if (food != null) {
            giveFood(menu, player, food, event.isShiftClick());
            return;
        }
        CheeseArmorPiece piece = FoodMenu.ARMOR_SLOTS.get(slot);
        if (piece != null) {
            giveArmor(menu, player, piece);
        }
    }

    @EventHandler
    public void onInventoryDrag(InventoryDragEvent event) {
        if (event.getView().getTopInventory().getHolder() instanceof FoodMenu) {
            event.setCancelled(true);
        }
    }

    static void giveFood(FoodMenu menu, Player player, FoodType type, boolean single) {
        if (!mayTake(player)) {
            return;
        }
        int amount = single ? 1 : FoodService.MAX_STACK_SIZE;
        ItemStack stack = menu.foodService().createItem(type, amount);
        give(player, stack, amount + "x " + type.displayName(), type.color());
    }

    static void giveArmor(FoodMenu menu, Player player, CheeseArmorPiece piece) {
        if (!mayTake(player)) {
            return;
        }
        give(player, menu.armorService().createItem(piece), piece.displayName(), TextColor.color(0xFFD84A));
    }

    private static boolean mayTake(Player player) {
        if (player.hasPermission(FoodMenu.PERMISSION_GIVE)) {
            return true;
        }
        player.sendMessage(Component.text("You do not have permission to take custom foods.", NamedTextColor.RED));
        player.playSound(player.getLocation(), "entity.villager.no", 0.8F, 1.0F);
        return false;
    }

    private static void give(Player player, ItemStack stack, String label, TextColor color) {
        Map<Integer, ItemStack> leftovers = player.getInventory().addItem(stack);
        int dropped = 0;
        for (ItemStack leftover : leftovers.values()) {
            dropped += leftover.getAmount();
            player.getWorld().dropItemNaturally(player.getLocation(), leftover);
        }
        Component message = Component.text("Received ", NamedTextColor.GRAY)
            .append(Component.text(label, color));
        if (dropped > 0) {
            message = message.append(Component.text(" (" + dropped + " dropped at your feet, inventory full)", NamedTextColor.GOLD));
        }
        player.sendActionBar(message);
        player.playSound(player.getLocation(), "entity.item.pickup", 0.8F, 1.15F);
    }
}
