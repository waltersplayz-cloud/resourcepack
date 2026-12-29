package com.waltersplayz.tastytreats;

import org.bukkit.Material;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.player.PlayerItemConsumeEvent;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.event.player.PlayerQuitEvent;

/** Connects Bukkit events to the food effect service and the cheese armor service. */
public final class FoodListener implements Listener {

    private final FoodService foodService;
    private final ArmorService armorService;

    public FoodListener(FoodService foodService, ArmorService armorService) {
        this.foodService = foodService;
        this.armorService = armorService;
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerItemConsume(PlayerItemConsumeEvent event) {
        if (event.getItem().getType() == Material.MILK_BUCKET) {
            // Milk clears potion effects, so it also ends an active food effect.
            foodService.clear(event.getPlayer(), false);
            return;
        }
        foodService.identify(event.getItem()).ifPresent(type -> foodService.apply(event.getPlayer(), type));
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onPlayerJoin(PlayerJoinEvent event) {
        foodService.restore(event.getPlayer());
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onPlayerQuit(PlayerQuitEvent event) {
        foodService.suspend(event.getPlayer());
        armorService.suspend(event.getPlayer());
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onPlayerDeath(PlayerDeathEvent event) {
        foodService.clear(event.getEntity(), false);
        armorService.suspend(event.getEntity());
    }
}
