package com.waltersplayz.tastytreats;

import org.bukkit.command.PluginCommand;
import org.bukkit.entity.Player;
import org.bukkit.plugin.java.JavaPlugin;

/** Plugin entry point for Tasty Treats. */
public final class TastyTreatsPlugin extends JavaPlugin {

    private FoodService foodService;

    @Override
    public void onEnable() {
        foodService = new FoodService(getLogger());

        PluginCommand command = getCommand("customfoods");
        if (command == null) {
            getLogger().severe("Command 'customfoods' is missing from plugin.yml; disabling TastyTreats.");
            getServer().getPluginManager().disablePlugin(this);
            return;
        }
        FoodCommand executor = new FoodCommand(this, foodService);
        command.setExecutor(executor);
        command.setTabCompleter(executor);

        getServer().getPluginManager().registerEvents(new FoodListener(foodService), this);

        for (Player player : getServer().getOnlinePlayers()) {
            foodService.restore(player);
        }
        getServer().getScheduler().runTaskTimer(this, foodService::tick, 20L, 20L);
        getLogger().info("TastyTreats enabled: 3 custom foods, 3-minute effects, Paper 26.2.");
    }

    @Override
    public void onDisable() {
        if (foodService == null) {
            return;
        }
        for (Player player : getServer().getOnlinePlayers()) {
            foodService.suspend(player);
        }
    }

    public FoodService getFoodService() {
        return foodService;
    }
}
