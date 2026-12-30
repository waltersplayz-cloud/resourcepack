package com.waltersplayz.tastytreats;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import org.bukkit.Material;
import org.bukkit.inventory.ItemStack;

/**
 * The 14 dishes that cook in the Oven. Each recipe lists its exact ingredients,
 * how many of each are needed, and how long it takes in the pan.
 *
 * <p>An ingredient is either a vanilla item (matched by material) or one of the
 * plugin's custom foods (matched by its custom data marker, so a plain cookie
 * never counts as a Block of Cheese or a Burger). A recipe matches when the
 * four ingredient slots hold exactly its ingredients and nothing else.</p>
 */
public enum OvenRecipe {
    FRIED_EGG(FoodType.FRIED_EGG, 4, List.of(Ingredient.vanilla(Material.EGG, "Egg", 1))),
    BACON(FoodType.BACON, 5, List.of(Ingredient.vanilla(Material.PORKCHOP, "Raw Porkchop", 1))),
    CHEESY_OMELETTE(FoodType.CHEESY_OMELETTE, 6, List.of(
        Ingredient.vanilla(Material.EGG, "Egg", 2),
        Ingredient.custom(FoodType.BLOCK_OF_CHEESE, 1)
    )),
    BREAKFAST_PLATE(FoodType.BREAKFAST_PLATE, 6, List.of(
        Ingredient.vanilla(Material.EGG, "Egg", 1),
        Ingredient.vanilla(Material.BREAD, "Bread", 1),
        Ingredient.custom(FoodType.BACON, 1)
    )),
    PANCAKES(FoodType.PANCAKES, 6, List.of(
        Ingredient.vanilla(Material.WHEAT, "Wheat", 2),
        Ingredient.vanilla(Material.EGG, "Egg", 1),
        Ingredient.vanilla(Material.SUGAR, "Sugar", 1)
    )),
    CHORUS_CREPE(FoodType.CHORUS_CREPE, 5, List.of(
        Ingredient.vanilla(Material.CHORUS_FRUIT, "Chorus Fruit", 1),
        Ingredient.vanilla(Material.EGG, "Egg", 1),
        Ingredient.vanilla(Material.SUGAR, "Sugar", 1)
    )),
    DONUT(FoodType.DONUT, 7, List.of(
        Ingredient.vanilla(Material.WHEAT, "Wheat", 1),
        Ingredient.vanilla(Material.EGG, "Egg", 1),
        Ingredient.vanilla(Material.SUGAR, "Sugar", 1),
        Ingredient.vanilla(Material.SWEET_BERRIES, "Sweet Berries", 1)
    )),
    FISH_AND_CHIPS(FoodType.FISH_AND_CHIPS, 8, List.of(
        Ingredient.vanilla(Material.COD, "Raw Cod", 1),
        Ingredient.vanilla(Material.POTATO, "Potato", 1)
    )),
    SEARED_SALMON(FoodType.SEARED_SALMON, 7, List.of(
        Ingredient.vanilla(Material.SALMON, "Raw Salmon", 1),
        Ingredient.vanilla(Material.SWEET_BERRIES, "Sweet Berries", 1)
    )),
    STEAK_DINNER(FoodType.STEAK_DINNER, 9, List.of(
        Ingredient.vanilla(Material.COOKED_BEEF, "Cooked Beef", 1),
        Ingredient.vanilla(Material.CARROT, "Carrot", 1),
        Ingredient.vanilla(Material.POTATO, "Potato", 1)
    )),
    NUGGETS(FoodType.NUGGETS, 6, List.of(
        Ingredient.vanilla(Material.CHICKEN, "Raw Chicken", 1),
        Ingredient.vanilla(Material.EGG, "Egg", 1),
        Ingredient.vanilla(Material.WHEAT, "Wheat", 1)
    )),
    VEGGIE_STIR_FRY(FoodType.VEGGIE_STIR_FRY, 7, List.of(
        Ingredient.vanilla(Material.CARROT, "Carrot", 1),
        Ingredient.vanilla(Material.BEETROOT, "Beetroot", 1),
        Ingredient.vanilla(Material.WHEAT, "Wheat", 1),
        Ingredient.vanilla(Material.BROWN_MUSHROOM, "Brown Mushroom", 1)
    )),
    LOADED_FRIES(FoodType.LOADED_FRIES, 8, List.of(
        Ingredient.vanilla(Material.POTATO, "Potato", 1),
        Ingredient.custom(FoodType.BACON, 1),
        Ingredient.custom(FoodType.BLOCK_OF_CHEESE, 1)
    )),
    GOURMET_MEAL(FoodType.GOURMET_MEAL, 12, List.of(
        Ingredient.custom(FoodType.BURGER, 1),
        Ingredient.custom(FoodType.FRIED_EGG, 1),
        Ingredient.custom(FoodType.BACON, 1),
        Ingredient.custom(FoodType.GRILLED_CHEESE, 1)
    ));

    private final FoodType dish;
    private final int cookSeconds;
    private final List<Ingredient> ingredients;

    OvenRecipe(FoodType dish, int cookSeconds, List<Ingredient> ingredients) {
        this.dish = dish;
        this.cookSeconds = cookSeconds;
        this.ingredients = List.copyOf(ingredients);
    }

    /** The recipe id, which is also the dish id, for example {@code fried_egg}. */
    public String id() {
        return dish.id();
    }

    public FoodType dish() {
        return dish;
    }

    public int cookSeconds() {
        return cookSeconds;
    }

    public long cookMillis() {
        return cookSeconds * 1000L;
    }

    public List<Ingredient> ingredients() {
        return ingredients;
    }

    /** The ingredient list as short text, for example {@code 2x Egg + 1x Block of Cheese}. */
    public String hint() {
        List<String> parts = new ArrayList<>();
        for (Ingredient ingredient : ingredients) {
            parts.add(ingredient.text());
        }
        return String.join(" + ", parts);
    }

    /** The tooltip line used for a dish in the menu and recipe book, for example {@code 2x Egg + 1x Block of Cheese (6s)}. */
    public String recipeLine() {
        return hint() + " (" + cookSeconds + "s)";
    }

    public static Optional<OvenRecipe> forDish(FoodType dish) {
        for (OvenRecipe recipe : values()) {
            if (recipe.dish == dish) {
                return Optional.of(recipe);
            }
        }
        return Optional.empty();
    }

    public static Optional<OvenRecipe> byId(String id) {
        if (id == null || id.isBlank()) {
            return Optional.empty();
        }
        for (OvenRecipe recipe : values()) {
            if (recipe.id().equals(id)) {
                return Optional.of(recipe);
            }
        }
        return Optional.empty();
    }

    /**
     * Returns the recipe whose ingredients exactly match the non-empty items in
     * {@code slots}, or empty when the items do not make any recipe.
     */
    public static Optional<OvenRecipe> match(List<ItemStack> slots, FoodService foodService) {
        Objects.requireNonNull(slots, "slots");
        Objects.requireNonNull(foodService, "foodService");
        Map<Material, Integer> vanilla = new EnumMap<>(Material.class);
        Map<FoodType, Integer> custom = new EnumMap<>(FoodType.class);
        for (ItemStack stack : slots) {
            if (stack == null || stack.getType().isAir() || stack.getAmount() <= 0) {
                continue;
            }
            FoodType food = foodService.identify(stack).orElse(null);
            if (food != null) {
                custom.merge(food, stack.getAmount(), Integer::sum);
            } else {
                vanilla.merge(stack.getType(), stack.getAmount(), Integer::sum);
            }
        }
        if (vanilla.isEmpty() && custom.isEmpty()) {
            return Optional.empty();
        }
        for (OvenRecipe recipe : values()) {
            if (recipe.matches(vanilla, custom)) {
                return Optional.of(recipe);
            }
        }
        return Optional.empty();
    }

    /** True when the item can go into an ingredient slot for at least one recipe. */
    public static boolean isIngredient(ItemStack stack, FoodService foodService) {
        if (stack == null || stack.getType().isAir()) {
            return false;
        }
        for (OvenRecipe recipe : values()) {
            for (Ingredient ingredient : recipe.ingredients) {
                if (ingredient.matches(stack, foodService)) {
                    return true;
                }
            }
        }
        return false;
    }

    private boolean matches(Map<Material, Integer> vanilla, Map<FoodType, Integer> custom) {
        Map<Material, Integer> neededVanilla = new EnumMap<>(Material.class);
        Map<FoodType, Integer> neededCustom = new EnumMap<>(FoodType.class);
        for (Ingredient ingredient : ingredients) {
            if (ingredient.food() != null) {
                neededCustom.merge(ingredient.food(), ingredient.count(), Integer::sum);
            } else {
                neededVanilla.merge(ingredient.material(), ingredient.count(), Integer::sum);
            }
        }
        return neededVanilla.equals(vanilla) && neededCustom.equals(custom);
    }

    /**
     * One recipe ingredient: a vanilla material or one of the plugin's custom
     * foods, with the total count the recipe needs.
     */
    public record Ingredient(String label, Material material, FoodType food, int count) {

        public Ingredient {
            Objects.requireNonNull(label, "label");
            if ((material == null) == (food == null)) {
                throw new IllegalArgumentException("an ingredient needs exactly one of material or food");
            }
            if (count < 1) {
                throw new IllegalArgumentException("count must be at least 1: " + count);
            }
        }

        public static Ingredient vanilla(Material material, String label, int count) {
            return new Ingredient(label, Objects.requireNonNull(material, "material"), null, count);
        }

        public static Ingredient custom(FoodType food, int count) {
            Objects.requireNonNull(food, "food");
            return new Ingredient(food.displayName(), null, food, count);
        }

        public boolean matches(ItemStack stack, FoodService foodService) {
            if (stack == null || stack.getType().isAir()) {
                return false;
            }
            if (food != null) {
                return foodService.identify(stack).orElse(null) == food;
            }
            return foodService.identify(stack).isEmpty() && stack.getType() == material;
        }

        /** Short text such as {@code 2x Egg}. */
        public String text() {
            return count + "x " + label;
        }

        /** Builds the ingredient stack that goes into one ingredient slot for this ingredient. */
        public ItemStack toStack(FoodService foodService) {
            if (food != null) {
                return foodService.createItem(food, count);
            }
            return new ItemStack(material, count);
        }
    }
}
