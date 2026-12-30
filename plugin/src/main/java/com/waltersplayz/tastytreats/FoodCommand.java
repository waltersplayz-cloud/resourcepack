package com.waltersplayz.tastytreats;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.command.TabExecutor;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;

/**
 * Handles {@code /customfoods} (opens the item menu), {@code /customfoods menu},
 * {@code /customfoods give <player> <food|oven|pan> [amount]},
 * {@code /customfoods armor <player> [piece]}, and {@code list}.
 */
public final class FoodCommand implements TabExecutor {

    private static final String PERMISSION_COMMAND = "tastytreats.command";
    private static final String PERMISSION_GIVE = "tastytreats.give";
    private static final int MAX_GIVE_AMOUNT = 64;

    private final FoodService foodService;
    private final ArmorService armorService;
    private final RecipeService recipeService;
    private final CookwareService cookwareService;

    public FoodCommand(FoodService foodService, ArmorService armorService, RecipeService recipeService, CookwareService cookwareService) {
        this.foodService = foodService;
        this.armorService = armorService;
        this.recipeService = recipeService;
        this.cookwareService = cookwareService;
    }

    @Override
    public boolean onCommand(CommandSender sender, Command command, String label, String[] args) {
        if (args.length == 0) {
            openMenu(sender, label);
            return true;
        }

        String subcommand = args[0].toLowerCase(Locale.ROOT);
        if (subcommand.equals("list")) {
            listItems(sender, label);
            return true;
        }
        if (subcommand.equals("menu") || subcommand.equals("gui")) {
            openMenu(sender, label);
            return true;
        }
        if (subcommand.equals("armor")) {
            giveArmor(sender, label, args);
            return true;
        }
        if (!subcommand.equals("give")) {
            sendUsage(sender, label);
            return true;
        }
        if (!sender.hasPermission(PERMISSION_GIVE)) {
            sender.sendMessage(Component.text("You do not have permission to give custom foods.", NamedTextColor.RED));
            return true;
        }
        if (args.length < 3) {
            sendUsage(sender, label);
            return true;
        }

        Player target = findOnlinePlayer(args[1]);
        if (target == null) {
            sender.sendMessage(Component.text("Player not found or not online: " + args[1], NamedTextColor.RED));
            return true;
        }

        FoodType type = FoodType.byId(args[2]).orElse(null);
        CookwareType cookware = type == null ? CookwareType.byId(args[2]).orElse(null) : null;
        if (type == null && cookware == null) {
            sender.sendMessage(Component.text("Unknown food: " + args[2] + ". Use one of: " + foodIds() + ", oven, pan.", NamedTextColor.RED));
            return true;
        }

        int amount = 1;
        if (args.length >= 4) {
            try {
                amount = Integer.parseInt(args[3]);
            } catch (NumberFormatException exception) {
                sender.sendMessage(Component.text("Amount must be a number from 1 to " + MAX_GIVE_AMOUNT + ".", NamedTextColor.RED));
                return true;
            }
            if (amount < 1 || amount > MAX_GIVE_AMOUNT) {
                sender.sendMessage(Component.text("Amount must be a number from 1 to " + MAX_GIVE_AMOUNT + ".", NamedTextColor.RED));
                return true;
            }
        }

        if (type != null) {
            give(target, type, amount);
            sender.sendMessage(Component.text("Gave " + amount + "x " + type.displayName() + " to " + target.getName() + ".", NamedTextColor.GREEN));
            if (!sender.equals(target)) {
                target.sendMessage(Component.text("You received " + amount + "x " + type.displayName() + ".", NamedTextColor.GREEN));
            }
            return true;
        }
        giveCookware(target, cookware, amount);
        sender.sendMessage(Component.text("Gave " + amount + "x " + cookware.displayName() + " to " + target.getName() + ".", NamedTextColor.GREEN));
        if (!sender.equals(target)) {
            target.sendMessage(Component.text("You received " + amount + "x " + cookware.displayName() + ".", NamedTextColor.GREEN));
        }
        return true;
    }

    private void openMenu(CommandSender sender, String label) {
        if (!(sender instanceof Player player)) {
            sender.sendMessage(Component.text(
                "The Tasty Treats menu can only be opened by a player. Use /" + label + " give <player> <food> [amount] from the console.",
                NamedTextColor.RED
            ));
            return;
        }
        FoodMenu.open(player, foodService, armorService, recipeService, cookwareService);
    }

    private void giveArmor(CommandSender sender, String label, String[] args) {
        if (!sender.hasPermission(PERMISSION_GIVE)) {
            sender.sendMessage(Component.text("You do not have permission to give cheese armor.", NamedTextColor.RED));
            return;
        }
        if (args.length < 2) {
            sendUsage(sender, label);
            return;
        }

        Player target = findOnlinePlayer(args[1]);
        if (target == null) {
            sender.sendMessage(Component.text("Player not found or not online: " + args[1], NamedTextColor.RED));
            return;
        }

        if (args.length >= 3 && !args[2].equalsIgnoreCase("set") && !args[2].equalsIgnoreCase("all")) {
            CheeseArmorPiece piece = CheeseArmorPiece.byId(args[2]).orElse(null);
            if (piece == null) {
                sender.sendMessage(Component.text(
                    "Unknown cheese armor piece: " + args[2] + ". Use helmet, chestplate, leggings, or boots.",
                    NamedTextColor.RED
                ));
                return;
            }
            giveArmorPiece(target, piece);
            sender.sendMessage(Component.text("Gave " + piece.displayName() + " to " + target.getName() + ".", NamedTextColor.GREEN));
            if (!sender.equals(target)) {
                target.sendMessage(Component.text("You received " + piece.displayName() + ".", NamedTextColor.GREEN));
            }
            return;
        }

        for (CheeseArmorPiece piece : CheeseArmorPiece.values()) {
            giveArmorPiece(target, piece);
        }
        sender.sendMessage(Component.text("Gave the full Cheese Armor set to " + target.getName() + ".", NamedTextColor.GREEN));
        if (!sender.equals(target)) {
            target.sendMessage(Component.text("You received the full Cheese Armor set.", NamedTextColor.GREEN));
        }
    }

    private void giveArmorPiece(Player target, CheeseArmorPiece piece) {
        Map<Integer, ItemStack> leftovers = target.getInventory().addItem(armorService.createItem(piece));
        for (ItemStack leftover : leftovers.values()) {
            target.getWorld().dropItemNaturally(target.getLocation(), leftover);
        }
    }

    private void give(Player target, FoodType type, int amount) {
        int remaining = amount;
        while (remaining > 0) {
            int stackSize = Math.min(remaining, FoodService.MAX_STACK_SIZE);
            ItemStack stack = foodService.createItem(type, stackSize);
            Map<Integer, ItemStack> leftovers = target.getInventory().addItem(stack);
            for (ItemStack leftover : leftovers.values()) {
                target.getWorld().dropItemNaturally(target.getLocation(), leftover);
            }
            remaining -= stackSize;
        }
    }

    private void giveCookware(Player target, CookwareType type, int amount) {
        int remaining = amount;
        while (remaining > 0) {
            int stackSize = Math.min(remaining, CookwareService.MAX_STACK_SIZE);
            ItemStack stack = cookwareService.createItem(type, stackSize);
            Map<Integer, ItemStack> leftovers = target.getInventory().addItem(stack);
            for (ItemStack leftover : leftovers.values()) {
                target.getWorld().dropItemNaturally(target.getLocation(), leftover);
            }
            remaining -= stackSize;
        }
    }

    private void listItems(CommandSender sender, String label) {
        sender.sendMessage(Component.text("Tasty Treats (" + FoodService.formatDuration(FoodService.DURATION_MILLIS) + " effects)", NamedTextColor.GOLD));
        for (FoodType type : FoodType.values()) {
            sender.sendMessage(Component.text(" - ", NamedTextColor.DARK_GRAY)
                .append(Component.text(type.displayName(), type.color()))
                .append(Component.text(" [" + type.id() + "]: ", NamedTextColor.WHITE))
                .append(Component.text(type.summary(), NamedTextColor.GRAY)));
        }
        sender.sendMessage(Component.text("Block of Cheese is placeable: put it on the ground, then right-click it to eat 7 slices like cake.", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("Oven cooking (" + OvenRecipe.values().length + " dishes, from Fried Egg to Gourmet Meal)", NamedTextColor.GOLD));
        sender.sendMessage(Component.text(" - ", NamedTextColor.DARK_GRAY)
            .append(Component.text("Craft an Oven and a Frying Pan, place the Oven, right-click it with the Pan, then right-click the Oven to open the cooking menu and Recipe Book.", NamedTextColor.GRAY)));
        sender.sendMessage(Component.text("Cheese Armor (wear all 4 pieces for the set bonus)", NamedTextColor.GOLD));
        for (CheeseArmorPiece piece : CheeseArmorPiece.values()) {
            sender.sendMessage(Component.text(" - ", NamedTextColor.DARK_GRAY)
                .append(Component.text(piece.displayName(), NamedTextColor.YELLOW))
                .append(Component.text(" [" + piece.id() + "]: ", NamedTextColor.WHITE))
                .append(Component.text(piece.summary(), NamedTextColor.GRAY)));
        }
        sender.sendMessage(Component.text(" Full set bonus: Resistance II, Fire Resistance", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("Every classic food, armor piece, the Oven and the Frying Pan has a crafting recipe. Cooked dishes are cooked in the Oven, not crafted. Hover an item in the menu to see it.", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("Use /" + label + " to open the item menu, /" + label + " give <player> <food|oven|pan> [amount], or /" + label + " armor <player> [piece]", NamedTextColor.GRAY));
    }

    private void sendUsage(CommandSender sender, String label) {
        sender.sendMessage(Component.text("Usage: ", NamedTextColor.GOLD)
            .append(Component.text("/" + label + " [menu|gui]", NamedTextColor.WHITE))
            .append(Component.text(" (open the item menu), ", NamedTextColor.GRAY))
            .append(Component.text("/" + label + " list", NamedTextColor.WHITE))
            .append(Component.text(", ", NamedTextColor.GRAY))
            .append(Component.text("/" + label + " give <player> <food|oven|pan> [amount]", NamedTextColor.WHITE))
            .append(Component.text(", or ", NamedTextColor.GRAY))
            .append(Component.text("/" + label + " armor <player> [helmet|chestplate|leggings|boots]", NamedTextColor.WHITE)));
    }

    private String foodIds() {
        List<String> ids = new ArrayList<>();
        for (FoodType type : FoodType.values()) {
            ids.add(type.id());
        }
        return String.join(", ", ids);
    }

    private Player findOnlinePlayer(String name) {
        Player exact = Bukkit.getPlayerExact(name);
        if (exact != null) {
            return exact;
        }
        for (Player player : Bukkit.getOnlinePlayers()) {
            if (player.getName().equalsIgnoreCase(name)) {
                return player;
            }
        }
        return null;
    }

    @Override
    public List<String> onTabComplete(CommandSender sender, Command command, String alias, String[] args) {
        String prefix = args.length == 0 ? "" : args[args.length - 1].toLowerCase(Locale.ROOT);
        if (args.length == 1) {
            List<String> choices = new ArrayList<>();
            if (sender.hasPermission(PERMISSION_COMMAND)) {
                choices.add("menu");
                choices.add("gui");
                choices.add("list");
            }
            if (sender.hasPermission(PERMISSION_GIVE)) {
                choices.add("armor");
                choices.add("give");
            }
            return filter(choices, prefix);
        }
        boolean givingArmor = args[0].equalsIgnoreCase("armor");
        if ((!args[0].equalsIgnoreCase("give") && !givingArmor) || !sender.hasPermission(PERMISSION_GIVE)) {
            return List.of();
        }
        if (args.length == 2) {
            List<String> names = new ArrayList<>();
            for (Player player : Bukkit.getOnlinePlayers()) {
                names.add(player.getName());
            }
            return filter(names, prefix);
        }
        if (args.length == 3) {
            if (givingArmor) {
                return filter(List.of("helmet", "chestplate", "leggings", "boots", "set"), prefix);
            }
            List<String> items = new ArrayList<>(Arrays.stream(FoodType.values()).map(FoodType::id).toList());
            items.add(CookwareType.OVEN.id());
            items.add(CookwareType.PAN.id());
            return filter(items, prefix);
        }
        if (args.length == 4 && !givingArmor) {
            return filter(List.of("1", "8", "16", "32", "64"), prefix);
        }
        return List.of();
    }

    private List<String> filter(List<String> choices, String prefix) {
        List<String> result = new ArrayList<>();
        for (String choice : choices) {
            if (choice.toLowerCase(Locale.ROOT).startsWith(prefix)) {
                result.add(choice);
            }
        }
        return result;
    }
}
