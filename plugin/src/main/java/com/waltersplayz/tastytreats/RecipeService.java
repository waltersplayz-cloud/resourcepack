package com.waltersplayz.tastytreats;

import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.Recipe;
import org.bukkit.inventory.RecipeChoice;
import org.bukkit.inventory.ShapedRecipe;
import org.bukkit.inventory.ShapelessRecipe;
import org.bukkit.plugin.Plugin;

/**
 * Registers the crafting recipes for the five classic foods, the Cheese Armor
 * pieces, the Oven and the Frying Pan.
 *
 * <p>The recipes are normal Bukkit recipes, so they appear in the recipe book and
 * produce the exact plugin-built item with its custom data marker. Ingredients
 * that mean a custom item (Block of Cheese) use an exact item choice, so a plain
 * cookie or a different food cannot stand in for it. The 14 oven dishes are not
 * crafting recipes: they are cooked in a placed oven (see {@link OvenRecipe}).</p>
 */
public final class RecipeService {

    public static final String NAMESPACE = "tastytreats";

    private static final Map<String, String> HINTS = buildHints();

    private final Plugin plugin;
    private final FoodService foodService;
    private final ArmorService armorService;
    private final CookwareService cookwareService;
    private final Map<String, Recipe> recipes = new LinkedHashMap<>();

    public RecipeService(Plugin plugin, FoodService foodService, ArmorService armorService, CookwareService cookwareService) {
        this.plugin = plugin;
        this.foodService = foodService;
        this.armorService = armorService;
        this.cookwareService = cookwareService;
    }

    /** Short recipe text shown in the menu lore and used by docs and tests, keyed by item id. */
    public static Map<String, String> hints() {
        return HINTS;
    }

    public static NamespacedKey keyFor(String itemId) {
        return NamespacedKey.fromString(NAMESPACE + ":" + itemId);
    }

    /** Adds the recipes. Any old recipe with the same key is replaced first. */
    public void register() {
        recipes.clear();
        registerFoodRecipes();
        registerArmorRecipes();
        registerCookwareRecipes();
        for (Map.Entry<String, Recipe> entry : recipes.entrySet()) {
            NamespacedKey key = keyFor(entry.getKey());
            Bukkit.removeRecipe(key);
            if (!Bukkit.addRecipe(entry.getValue())) {
                plugin.getLogger().warning("Could not register crafting recipe " + key);
            }
        }
    }

    /** Removes the recipes that this service registered. */
    public void unregister() {
        for (String itemId : recipes.keySet()) {
            Bukkit.removeRecipe(keyFor(itemId));
        }
        recipes.clear();
    }

    /** The recipe text for an item id, or {@code null} when the item has no recipe. */
    public String hintFor(String itemId) {
        return HINTS.get(itemId);
    }

    /** The recipe built for an item id, when {@link #register()} has run. */
    public Optional<Recipe> recipe(String itemId) {
        return Optional.ofNullable(recipes.get(itemId));
    }

    private void registerFoodRecipes() {
        // Burger: bread, cooked beef, bread in a vertical column.
        addShaped(
            FoodType.BURGER.id(),
            foodService.createItem(FoodType.BURGER, 1),
            new String[] {"B", "M", "B"},
            Map.of('B', material(Material.BREAD), 'M', material(Material.COOKED_BEEF))
        );

        // Orange Juice: a glass bottle, three glow berries, and sugar.
        addShapeless(
            FoodType.ORANGE_JUICE.id(),
            foodService.createItem(FoodType.ORANGE_JUICE, 1),
            List.of(materials(Material.GLASS_BOTTLE, 1), materials(Material.GLOW_BERRIES, 3), materials(Material.SUGAR, 1))
        );

        // Block of Cheese: three honeycomb and one sugar in a 2x2 square.
        addShaped(
            FoodType.BLOCK_OF_CHEESE.id(),
            foodService.createItem(FoodType.BLOCK_OF_CHEESE, 1),
            new String[] {"HH", "HS"},
            Map.of('H', material(Material.HONEYCOMB), 'S', material(Material.SUGAR))
        );

        // Grilled Cheese: bread and one genuine Block of Cheese make two.
        addShapeless(
            FoodType.GRILLED_CHEESE.id(),
            foodService.createItem(FoodType.GRILLED_CHEESE, 2),
            List.of(materials(Material.BREAD, 1), cheeseBlocks(1))
        );

        // Mozzarella Sticks: one genuine Block of Cheese, bread, and an egg make four.
        addShapeless(
            FoodType.MOZZARELLA_STICKS.id(),
            foodService.createItem(FoodType.MOZZARELLA_STICKS, 4),
            List.of(cheeseBlocks(1), materials(Material.BREAD, 1), materials(Material.EGG, 1))
        );
    }

    private void registerArmorRecipes() {
        // Each piece upgrades the matching diamond armor item with genuine cheese blocks.
        addShapeless(
            CheeseArmorPiece.HELMET.id(),
            armorService.createItem(CheeseArmorPiece.HELMET),
            List.of(materials(Material.DIAMOND_HELMET, 1), cheeseBlocks(2))
        );
        addShapeless(
            CheeseArmorPiece.CHESTPLATE.id(),
            armorService.createItem(CheeseArmorPiece.CHESTPLATE),
            List.of(materials(Material.DIAMOND_CHESTPLATE, 1), cheeseBlocks(3))
        );
        addShapeless(
            CheeseArmorPiece.LEGGINGS.id(),
            armorService.createItem(CheeseArmorPiece.LEGGINGS),
            List.of(materials(Material.DIAMOND_LEGGINGS, 1), cheeseBlocks(3))
        );
        addShapeless(
            CheeseArmorPiece.BOOTS.id(),
            armorService.createItem(CheeseArmorPiece.BOOTS),
            List.of(materials(Material.DIAMOND_BOOTS, 1), cheeseBlocks(2))
        );
    }

    private void registerCookwareRecipes() {
        // Oven: iron ingots around a campfire, on a brick base.
        addShaped(
            CookwareType.OVEN.id(),
            cookwareService.createItem(CookwareType.OVEN, 1),
            new String[] {"III", "ICI", "BBB"},
            Map.of('I', material(Material.IRON_INGOT), 'C', material(Material.CAMPFIRE), 'B', material(Material.BRICKS))
        );

        // Frying Pan: a square iron pan with a stick handle.
        addShaped(
            CookwareType.PAN.id(),
            cookwareService.createItem(CookwareType.PAN, 1),
            new String[] {"  S", "I I", "III"},
            Map.of('S', material(Material.STICK), 'I', material(Material.IRON_INGOT))
        );
    }

    private void addShaped(String itemId, ItemStack result, String[] shape, Map<Character, RecipeChoice> ingredients) {
        ShapedRecipe recipe = new ShapedRecipe(keyFor(itemId), result);
        recipe.shape(shape);
        for (Map.Entry<Character, RecipeChoice> entry : ingredients.entrySet()) {
            recipe.setIngredient(entry.getKey(), entry.getValue());
        }
        recipes.put(itemId, recipe);
    }

    private void addShapeless(String itemId, ItemStack result, List<Ingredient> ingredients) {
        ShapelessRecipe recipe = new ShapelessRecipe(keyFor(itemId), result);
        for (Ingredient ingredient : ingredients) {
            for (int i = 0; i < ingredient.count(); i++) {
                recipe.addIngredient(ingredient.choice());
            }
        }
        recipes.put(itemId, recipe);
    }

    private static RecipeChoice material(Material material) {
        return new RecipeChoice.MaterialChoice(material);
    }

    private static Ingredient materials(Material material, int count) {
        return new Ingredient(new RecipeChoice.MaterialChoice(material), count);
    }

    /** Matches only a genuine Block of Cheese made by the plugin, not a plain cookie or another food. */
    private Ingredient cheeseBlocks(int count) {
        return new Ingredient(new RecipeChoice.ExactChoice(foodService.createItem(FoodType.BLOCK_OF_CHEESE, 1)), count);
    }

    private static Map<String, String> buildHints() {
        Map<String, String> hints = new LinkedHashMap<>();
        hints.put(FoodType.BURGER.id(), "Bread + Cooked Beef + Bread");
        hints.put(FoodType.ORANGE_JUICE.id(), "3x Glow Berries + Glass Bottle + Sugar");
        hints.put(FoodType.GRILLED_CHEESE.id(), "Bread + Block of Cheese (makes 2)");
        hints.put(FoodType.MOZZARELLA_STICKS.id(), "Block of Cheese + Bread + Egg (makes 4)");
        hints.put(FoodType.BLOCK_OF_CHEESE.id(), "3x Honeycomb + Sugar");
        hints.put(CheeseArmorPiece.HELMET.id(), "Diamond Helmet + 2x Block of Cheese");
        hints.put(CheeseArmorPiece.CHESTPLATE.id(), "Diamond Chestplate + 3x Block of Cheese");
        hints.put(CheeseArmorPiece.LEGGINGS.id(), "Diamond Leggings + 3x Block of Cheese");
        hints.put(CheeseArmorPiece.BOOTS.id(), "Diamond Boots + 2x Block of Cheese");
        hints.put(CookwareType.OVEN.id(), "5x Iron Ingot + Campfire + 3x Bricks");
        hints.put(CookwareType.PAN.id(), "Stick + 5x Iron Ingot");
        return Collections.unmodifiableMap(hints);
    }

    private record Ingredient(RecipeChoice choice, int count) {
    }
}
