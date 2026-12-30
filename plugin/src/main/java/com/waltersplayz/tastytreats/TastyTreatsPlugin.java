package com.waltersplayz.tastytreats;

import org.bukkit.Bukkit;
import org.bukkit.command.PluginCommand;
import org.bukkit.entity.Player;
import org.bukkit.inventory.Inventory;
import org.bukkit.plugin.java.JavaPlugin;

/** Plugin entry point for Tasty Treats. */
public final class TastyTreatsPlugin extends JavaPlugin {

    private FoodService foodService;
    private ArmorService armorService;
    private CookwareService cookwareService;
    private CheeseBlockService cheeseBlockService;
    private OvenService ovenService;
    private RecipeService recipeService;

    @Override
    public void onEnable() {
        foodService = new FoodService(getLogger());
        armorService = new ArmorService();
        cookwareService = new CookwareService();
        cheeseBlockService = new CheeseBlockService(foodService);
        ovenService = new OvenService(foodService, cheeseBlockService, cookwareService, getLogger());
        recipeService = new RecipeService(this, foodService, armorService, cookwareService);
        recipeService.register();

        PluginCommand command = getCommand("customfoods");
        if (command == null) {
            getLogger().severe("Command 'customfoods' is missing from plugin.yml; disabling TastyTreats.");
            getServer().getPluginManager().disablePlugin(this);
            return;
        }
        FoodCommand executor = new FoodCommand(foodService, armorService, recipeService, cookwareService);
        command.setExecutor(executor);
        command.setTabCompleter(executor);

        getServer().getPluginManager().registerEvents(new FoodListener(foodService, armorService), this);
        getServer().getPluginManager().registerEvents(new FoodMenuListener(), this);
        getServer().getPluginManager().registerEvents(new CheeseBlockListener(foodService, cheeseBlockService, ovenService), this);
        getServer().getPluginManager().registerEvents(new CookMenuListener(foodService, cookwareService, ovenService), this);
        getServer().getPluginManager().registerEvents(new CookingListener(foodService, cookwareService, ovenService), this);

        for (Player player : getServer().getOnlinePlayers()) {
            foodService.restore(player);
        }
        getServer().getScheduler().runTaskTimer(this, this::tickServices, 10L, 10L);
        getLogger().info("TastyTreats enabled: " + FoodType.values().length
            + " custom foods (14 cooked in the Oven), Oven + Frying Pan cooking, Cheese Armor, crafting recipes, /customfoods menu, placeable cheese block, 3-minute effects, Paper 26.2.");
    }

    private void tickServices() {
        foodService.tick();
        armorService.tick();
        ovenService.tick();
        refreshCookMenus();
    }

    /** Keeps an open cooking menu's progress bar and result slot up to date. */
    private void refreshCookMenus() {
        for (Player player : Bukkit.getOnlinePlayers()) {
            Inventory top = player.getOpenInventory().getTopInventory();
            if (top.getHolder() instanceof CookMenu menu) {
                menu.refresh();
            }
        }
    }

    @Override
    public void onDisable() {
        if (foodService == null) {
            return;
        }
        for (Player player : getServer().getOnlinePlayers()) {
            foodService.suspend(player);
            if (armorService != null) {
                armorService.suspend(player);
            }
        }
        if (recipeService != null) {
            recipeService.unregister();
        }
        if (ovenService != null) {
            ovenService.shutdown();
        }
    }
}
