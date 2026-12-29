package com.waltersplayz.tastytreats;

import org.bukkit.command.PluginCommand;
import org.bukkit.entity.Player;
import org.bukkit.plugin.java.JavaPlugin;

/** Plugin entry point for Tasty Treats. */
public final class TastyTreatsPlugin extends JavaPlugin {

    private FoodService foodService;
    private ArmorService armorService;
    private CheeseBlockService cheeseBlockService;
    private RecipeService recipeService;

    @Override
    public void onEnable() {
        foodService = new FoodService(getLogger());
        armorService = new ArmorService();
        cheeseBlockService = new CheeseBlockService(foodService);
        recipeService = new RecipeService(this, foodService, armorService);
        recipeService.register();

        PluginCommand command = getCommand("customfoods");
        if (command == null) {
            getLogger().severe("Command 'customfoods' is missing from plugin.yml; disabling TastyTreats.");
            getServer().getPluginManager().disablePlugin(this);
            return;
        }
        FoodCommand executor = new FoodCommand(foodService, armorService, recipeService);
        command.setExecutor(executor);
        command.setTabCompleter(executor);

        getServer().getPluginManager().registerEvents(new FoodListener(foodService, armorService), this);
        getServer().getPluginManager().registerEvents(new FoodMenuListener(), this);
        getServer().getPluginManager().registerEvents(new CheeseBlockListener(foodService, cheeseBlockService), this);

        for (Player player : getServer().getOnlinePlayers()) {
            foodService.restore(player);
        }
        getServer().getScheduler().runTaskTimer(this, this::tickServices, 10L, 10L);
        getLogger().info("TastyTreats enabled: 5 custom foods, Cheese Armor, crafting recipes, /customfoods menu, placeable cheese block, 3-minute effects, Paper 26.2.");
    }

    private void tickServices() {
        foodService.tick();
        armorService.tick();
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
    }
}
