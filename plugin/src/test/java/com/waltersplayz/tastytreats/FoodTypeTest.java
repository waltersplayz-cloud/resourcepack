package com.waltersplayz.tastytreats;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.HashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import net.kyori.adventure.key.Key;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.TextComponent;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Material;
import org.junit.jupiter.api.Test;

class FoodTypeTest {

    @Test
    void namesIdsAndAliasesAreStable() {
        assertEquals("burger", FoodType.BURGER.id());
        assertEquals("Burger", FoodType.BURGER.displayName());
        assertEquals("orange_juice", FoodType.ORANGE_JUICE.id());
        assertEquals("Orange Juice", FoodType.ORANGE_JUICE.displayName());
        assertEquals("grilled_cheese", FoodType.GRILLED_CHEESE.id());
        assertEquals("Grilled Cheese", FoodType.GRILLED_CHEESE.displayName());
        assertEquals("mozzarella_sticks", FoodType.MOZZARELLA_STICKS.id());
        assertEquals("Mozzarella Sticks", FoodType.MOZZARELLA_STICKS.displayName());
        assertEquals("block_of_cheese", FoodType.BLOCK_OF_CHEESE.id());
        assertEquals("Block of Cheese", FoodType.BLOCK_OF_CHEESE.displayName());

        assertEquals(Optional.of(FoodType.BURGER), FoodType.byId("Hamburger"));
        assertEquals(Optional.of(FoodType.ORANGE_JUICE), FoodType.byId("orange-juice"));
        assertEquals(Optional.of(FoodType.ORANGE_JUICE), FoodType.byId("OJ"));
        assertEquals(Optional.of(FoodType.GRILLED_CHEESE), FoodType.byId("grilled cheese"));
        assertEquals(Optional.of(FoodType.GRILLED_CHEESE), FoodType.byId("grilled_cheese"));
        assertEquals(Optional.of(FoodType.MOZZARELLA_STICKS), FoodType.byId("mozzarella sticks"));
        assertEquals(Optional.of(FoodType.MOZZARELLA_STICKS), FoodType.byId("Mozzarella"));
        assertEquals(Optional.of(FoodType.BLOCK_OF_CHEESE), FoodType.byId("block of cheese"));
        assertEquals(Optional.of(FoodType.BLOCK_OF_CHEESE), FoodType.byId("cheese-block"));
        assertTrue(FoodType.byId("pizza").isEmpty());
        assertTrue(FoodType.byId(null).isEmpty());
        assertTrue(FoodType.byId("  ").isEmpty());
        assertEquals(19, FoodType.values().length);
        assertEquals(5, FoodMenu.CLASSIC_FOOD_COUNT);
        assertEquals(14, FoodMenu.COOKED_FOOD_COUNT);

        // The 14 oven dishes.
        assertEquals("fried_egg", FoodType.FRIED_EGG.id());
        assertEquals("Fried Egg", FoodType.FRIED_EGG.displayName());
        assertEquals("bacon", FoodType.BACON.id());
        assertEquals("Bacon", FoodType.BACON.displayName());
        assertEquals("cheesy_omelette", FoodType.CHEESY_OMELETTE.id());
        assertEquals("breakfast_plate", FoodType.BREAKFAST_PLATE.id());
        assertEquals("pancakes", FoodType.PANCAKES.id());
        assertEquals("chorus_crepe", FoodType.CHORUS_CREPE.id());
        assertEquals("donut", FoodType.DONUT.id());
        assertEquals("fish_and_chips", FoodType.FISH_AND_CHIPS.id());
        assertEquals("seared_salmon", FoodType.SEARED_SALMON.id());
        assertEquals("steak_dinner", FoodType.STEAK_DINNER.id());
        assertEquals("nuggets", FoodType.NUGGETS.id());
        assertEquals("veggie_stir_fry", FoodType.VEGGIE_STIR_FRY.id());
        assertEquals("loaded_fries", FoodType.LOADED_FRIES.id());
        assertEquals("gourmet_meal", FoodType.GOURMET_MEAL.id());
        assertEquals("Gourmet Meal", FoodType.GOURMET_MEAL.displayName());
        assertEquals(Optional.of(FoodType.FRIED_EGG), FoodType.byId("egg"));
        assertEquals(Optional.of(FoodType.BACON), FoodType.byId("crispy bacon"));
        assertEquals(Optional.of(FoodType.CHEESY_OMELETTE), FoodType.byId("omelette"));
        assertEquals(Optional.of(FoodType.BREAKFAST_PLATE), FoodType.byId("full breakfast"));
        assertEquals(Optional.of(FoodType.CHORUS_CREPE), FoodType.byId("ender crepe"));
        assertEquals(Optional.of(FoodType.DONUT), FoodType.byId("doughnut"));
        assertEquals(Optional.of(FoodType.STEAK_DINNER), FoodType.byId("steak"));
        assertEquals(Optional.of(FoodType.NUGGETS), FoodType.byId("chicken nuggets"));
        assertEquals(Optional.of(FoodType.GOURMET_MEAL), FoodType.byId("Gourmet"));
    }

    @Test
    void cookedDishesHaveEffectsAndLore() {
        for (FoodType type : FoodType.values()) {
            if (type.ordinal() < FoodMenu.CLASSIC_FOOD_COUNT) {
                continue;
            }
            assertFalse(type.placeable(), type.id() + " must be a directly edible food");
            assertTrue(type.nutrition() >= 6, type.id() + " nutrition");
            assertTrue(type.saturation() >= type.nutrition() - 4, type.id() + " saturation");
            assertTrue(!type.summary().isEmpty(), type.id() + " needs at least one effect");
            String lore = plainLines(type.loreLines());
            assertTrue(lore.contains("When eaten:"), type.id() + " lore");
            assertTrue(lore.contains("Duration: 3:00"), type.id() + " duration");
            assertTrue(lore.contains("Only one food effect at a time."), type.id() + " rule");
        }
        assertEquals(20, FoodType.GOURMET_MEAL.nutrition());
        assertEquals(20.0F, FoodType.GOURMET_MEAL.saturation(), 1.0e-6F);
        assertEquals(0.40, FoodType.GOURMET_MEAL.scaleBonus(), 1.0e-9);
        assertEquals(0.25, FoodType.GOURMET_MEAL.speedMultiplier(), 1.0e-9);
        assertEquals(10.0, FoodType.GOURMET_MEAL.healthBonus(), 1.0e-9);
        assertTrue(FoodType.GOURMET_MEAL.regenerates());
        assertEquals("A sunny-side-up egg with crisp golden edges.", plainLines(FoodType.FRIED_EGG.loreLines()).lines().findFirst().orElse(""));
    }

    @Test
    void blockOfCheeseSliceCountMatchesLore() {
        assertTrue(plainLines(FoodType.BLOCK_OF_CHEESE.loreLines()).contains("Each slice (7 per block):"));
        assertEquals(7, CheeseBlockService.SLICES);
    }

    @Test
    void effectValuesMatchTheDocumentedLore() {
        assertEquals(0.35, FoodType.BURGER.scaleBonus(), 1.0e-9);
        assertEquals(-0.25, FoodType.BURGER.speedMultiplier(), 1.0e-9);
        assertEquals(8.0, FoodType.BURGER.healthBonus(), 1.0e-9);
        assertEquals(-0.30, FoodType.ORANGE_JUICE.scaleBonus(), 1.0e-9);
        assertEquals(0.35, FoodType.ORANGE_JUICE.speedMultiplier(), 1.0e-9);
        assertEquals(0.0, FoodType.ORANGE_JUICE.healthBonus(), 1.0e-9);
        assertEquals(0.0, FoodType.GRILLED_CHEESE.scaleBonus(), 1.0e-9);
        assertEquals(-0.35, FoodType.GRILLED_CHEESE.speedMultiplier(), 1.0e-9);
        assertEquals(0.0, FoodType.GRILLED_CHEESE.healthBonus(), 1.0e-9);
        assertTrue(FoodType.GRILLED_CHEESE.regenerates());
        assertEquals(0.0, FoodType.MOZZARELLA_STICKS.scaleBonus(), 1.0e-9);
        assertEquals(0.20, FoodType.MOZZARELLA_STICKS.speedMultiplier(), 1.0e-9);
        assertEquals(4.0, FoodType.MOZZARELLA_STICKS.healthBonus(), 1.0e-9);
        assertEquals(0.0, FoodType.BLOCK_OF_CHEESE.scaleBonus(), 1.0e-9);
        assertEquals(-0.40, FoodType.BLOCK_OF_CHEESE.speedMultiplier(), 1.0e-9);
        assertEquals(12.0, FoodType.BLOCK_OF_CHEESE.healthBonus(), 1.0e-9);

        String burgerLore = plainLines(FoodType.BURGER.loreLines());
        assertTrue(burgerLore.contains("+35% Size"));
        assertTrue(burgerLore.contains("-25% Movement Speed"));
        assertTrue(burgerLore.contains("+8 Max Health (4 hearts)"));
        assertTrue(burgerLore.contains("Duration: 3:00"));

        String juiceLore = plainLines(FoodType.ORANGE_JUICE.loreLines());
        assertTrue(juiceLore.contains("When drunk:"));
        assertTrue(juiceLore.contains("-30% Size"));
        assertTrue(juiceLore.contains("+35% Movement Speed"));
        assertTrue(juiceLore.contains("Duration: 3:00"));

        String cheeseLore = plainLines(FoodType.GRILLED_CHEESE.loreLines());
        assertTrue(cheeseLore.contains("-35% Movement Speed"));
        assertTrue(cheeseLore.contains("Regeneration I"));
        assertTrue(cheeseLore.contains("Duration: 3:00"));

        String sticksLore = plainLines(FoodType.MOZZARELLA_STICKS.loreLines());
        assertTrue(sticksLore.contains("+20% Movement Speed"));
        assertTrue(sticksLore.contains("+4 Max Health (2 hearts)"));
        assertTrue(sticksLore.contains("Duration: 3:00"));
        assertTrue(FoodType.MOZZARELLA_STICKS.summary().contains("+20% speed, +4 max health"));

        String blockLore = plainLines(FoodType.BLOCK_OF_CHEESE.loreLines());
        assertTrue(blockLore.contains("Place it, then eat it slice by slice like cake."));
        assertTrue(blockLore.contains("Each slice (7 per block):"));
        assertTrue(blockLore.contains("-40% Movement Speed"));
        assertTrue(blockLore.contains("+12 Max Health (6 hearts)"));
        assertTrue(blockLore.contains("Duration: 3:00"));
        assertTrue(FoodType.BLOCK_OF_CHEESE.summary().contains("-40% speed, +12 max health"));

        // The Block of Cheese is placed and eaten in slices: its values are per slice.
        assertTrue(FoodType.BLOCK_OF_CHEESE.placeable());
        for (FoodType type : FoodType.values()) {
            if (type != FoodType.BLOCK_OF_CHEESE) {
                assertFalse(type.placeable(), type.id() + " must stay a directly edible food");
            }
        }
        assertEquals(2, FoodType.BLOCK_OF_CHEESE.nutrition());
        assertEquals(2.0F, FoodType.BLOCK_OF_CHEESE.saturation(), 1.0e-6F);
    }

    @Test
    void placedCheeseBlockModelsCoverSevenBites() {
        assertEquals(7, CheeseBlockService.SLICES);
        assertEquals(0.875F, CheeseBlockService.HITBOX_WIDTH, 1.0e-6F);
        assertEquals(0.5F, CheeseBlockService.HITBOX_HEIGHT, 1.0e-6F);
        for (int bites = 0; bites < CheeseBlockService.SLICES; bites++) {
            Key expected = Key.key("foodpack", "cheese/bites_" + bites);
            assertEquals(expected, CheeseBlockService.modelForBites(bites));
            assertEquals("foodpack:cheese/bites_" + bites, CheeseBlockService.modelForBites(bites).toString());
        }
        assertThrows(IllegalArgumentException.class, () -> CheeseBlockService.modelForBites(-1));
        assertThrows(IllegalArgumentException.class, () -> CheeseBlockService.modelForBites(7));
    }

    @Test
    void durationsAreThreeMinutes() {
        assertEquals(180, FoodService.DURATION_SECONDS);
        assertEquals(3600, FoodService.DURATION_TICKS);
        assertEquals(180_000L, FoodService.DURATION_MILLIS);
        assertEquals("3:00", FoodService.formatDuration(FoodService.DURATION_MILLIS));
        assertEquals("2:05", FoodService.formatDuration(125_000L));
        assertEquals("0:01", FoodService.formatDuration(1L));
        assertEquals("0:00", FoodService.formatDuration(0L));
        assertEquals("0:00", FoodService.formatDuration(-500L));
    }

    @Test
    void cheeseArmorValuesAndLoreAreStable() {
        assertEquals(4, CheeseArmorPiece.values().length);
        assertEquals("cheese_helmet", CheeseArmorPiece.HELMET.id());
        assertEquals(Material.DIAMOND_HELMET, CheeseArmorPiece.HELMET.material());
        assertEquals("cheese_chestplate", CheeseArmorPiece.CHESTPLATE.id());
        assertEquals(Material.DIAMOND_CHESTPLATE, CheeseArmorPiece.CHESTPLATE.material());
        assertEquals("cheese_leggings", CheeseArmorPiece.LEGGINGS.id());
        assertEquals(Material.DIAMOND_LEGGINGS, CheeseArmorPiece.LEGGINGS.material());
        assertEquals("cheese_boots", CheeseArmorPiece.BOOTS.id());
        assertEquals(Material.DIAMOND_BOOTS, CheeseArmorPiece.BOOTS.material());

        double totalArmor = 0.0;
        double totalToughness = 0.0;
        double totalKnockback = 0.0;
        Set<String> ids = new HashSet<>();
        for (CheeseArmorPiece piece : CheeseArmorPiece.values()) {
            assertTrue(ids.add(piece.id()), "duplicate armor id " + piece.id());
            totalArmor += piece.armor();
            totalToughness += piece.toughness();
            totalKnockback += piece.knockbackResistance();
            assertEquals(4, piece.enchantmentLevels().get("protection"));
            assertEquals(3, piece.enchantmentLevels().get("unbreaking"));
            assertEquals(1, piece.enchantmentLevels().get("mending"));
            assertNotNull(piece.displayNameComponent());
            String lore = plainLines(piece.loreLines());
            assertTrue(lore.contains("Full set bonus:"));
            assertTrue(lore.contains("Resistance II"));
            assertTrue(lore.contains("Fire Resistance"));
            assertTrue(lore.contains("The best armor in the world."));
        }
        // Minecraft 26.2 caps armor at 30, toughness at 20, and knockback resistance at 1.0.
        assertEquals(30.0, totalArmor, 1.0e-9);
        assertEquals(20.0, totalToughness, 1.0e-9);
        assertEquals(1.0, totalKnockback, 1.0e-9);
        assertEquals(5.0, CheeseArmorPiece.HELMET.armor(), 1.0e-9);
        assertEquals(4.0, CheeseArmorPiece.HELMET.toughness(), 1.0e-9);
        assertEquals(11.0, CheeseArmorPiece.CHESTPLATE.armor(), 1.0e-9);
        assertEquals(7.0, CheeseArmorPiece.CHESTPLATE.toughness(), 1.0e-9);
        assertEquals(9.0, CheeseArmorPiece.LEGGINGS.armor(), 1.0e-9);
        assertEquals(5.0, CheeseArmorPiece.LEGGINGS.toughness(), 1.0e-9);
        assertEquals(5.0, CheeseArmorPiece.BOOTS.armor(), 1.0e-9);
        assertEquals(4.0, CheeseArmorPiece.BOOTS.toughness(), 1.0e-9);
        assertEquals(3, CheeseArmorPiece.HELMET.enchantmentLevels().get("respiration"));
        assertEquals(1, CheeseArmorPiece.HELMET.enchantmentLevels().get("aqua_affinity"));
        assertEquals(4, CheeseArmorPiece.BOOTS.enchantmentLevels().get("feather_falling"));
        assertEquals(3, CheeseArmorPiece.BOOTS.enchantmentLevels().get("depth_strider"));
        assertEquals(3, CheeseArmorPiece.BOOTS.enchantmentLevels().get("soul_speed"));
        assertEquals(3, CheeseArmorPiece.CHESTPLATE.enchantmentLevels().get("thorns"));
        assertEquals(3, CheeseArmorPiece.LEGGINGS.enchantmentLevels().get("swift_sneak"));
        assertEquals(5, CheeseArmorPiece.HELMET.enchantmentLevels().size());
        assertEquals(4, CheeseArmorPiece.CHESTPLATE.enchantmentLevels().size());
        assertEquals(4, CheeseArmorPiece.LEGGINGS.enchantmentLevels().size());
        assertEquals(6, CheeseArmorPiece.BOOTS.enchantmentLevels().size());

        assertEquals(Optional.of(CheeseArmorPiece.HELMET), CheeseArmorPiece.byId("cheese helmet"));
        assertEquals(Optional.of(CheeseArmorPiece.HELMET), CheeseArmorPiece.byId("helmet"));
        assertEquals(Optional.of(CheeseArmorPiece.CHESTPLATE), CheeseArmorPiece.byId("chest_plate"));
        assertEquals(Optional.of(CheeseArmorPiece.LEGGINGS), CheeseArmorPiece.byId("legs"));
        assertEquals(Optional.of(CheeseArmorPiece.BOOTS), CheeseArmorPiece.byId("feet"));
        assertTrue(CheeseArmorPiece.byId("shield").isEmpty());
        assertTrue(CheeseArmorPiece.byId(null).isEmpty());
        assertEquals(Key.key("foodpack", "cheese"), ArmorService.EQUIPMENT_ASSET);
        assertEquals(1, ArmorService.RESISTANCE_AMPLIFIER);
        assertEquals(0, ArmorService.FIRE_RESISTANCE_AMPLIFIER);
    }

    @Test
    void recipeHintsAndMenuLayoutCoverEveryItem() {
        assertEquals(11, RecipeService.hints().size());
        for (int i = 0; i < FoodMenu.CLASSIC_FOOD_COUNT; i++) {
            FoodType type = FoodType.values()[i];
            assertNotNull(RecipeService.hints().get(type.id()), "missing recipe hint for " + type.id());
        }
        for (CheeseArmorPiece piece : CheeseArmorPiece.values()) {
            assertNotNull(RecipeService.hints().get(piece.id()), "missing recipe hint for " + piece.id());
        }
        assertEquals("5x Iron Ingot + Campfire + 3x Bricks", RecipeService.hints().get("oven"));
        assertEquals("Stick + 5x Iron Ingot", RecipeService.hints().get("pan"));
        assertEquals("Stick + 5x Iron Ingot", RecipeService.hints().get(CookwareType.PAN.id()));
        for (int i = FoodMenu.CLASSIC_FOOD_COUNT; i < FoodType.values().length; i++) {
            FoodType dish = FoodType.values()[i];
            assertEquals(null, RecipeService.hints().get(dish.id()), dish.id() + " is cooked, not crafted");
        }
        assertEquals("Bread + Cooked Beef + Bread", RecipeService.hints().get("burger"));
        assertEquals("3x Glow Berries + Glass Bottle + Sugar", RecipeService.hints().get("orange_juice"));
        assertEquals("Bread + Block of Cheese (makes 2)", RecipeService.hints().get("grilled_cheese"));
        assertEquals("Block of Cheese + Bread + Egg (makes 4)", RecipeService.hints().get("mozzarella_sticks"));
        assertEquals("3x Honeycomb + Sugar", RecipeService.hints().get("block_of_cheese"));
        assertEquals("Diamond Helmet + 2x Block of Cheese", RecipeService.hints().get("cheese_helmet"));
        assertEquals("Diamond Chestplate + 3x Block of Cheese", RecipeService.hints().get("cheese_chestplate"));
        assertEquals("Diamond Leggings + 3x Block of Cheese", RecipeService.hints().get("cheese_leggings"));
        assertEquals("Diamond Boots + 2x Block of Cheese", RecipeService.hints().get("cheese_boots"));

        assertEquals(org.bukkit.NamespacedKey.fromString("tastytreats:burger"), RecipeService.keyFor("burger"));
        assertEquals(org.bukkit.NamespacedKey.fromString("tastytreats:cheese_boots"), RecipeService.keyFor("cheese_boots"));

        assertEquals(54, FoodMenu.SIZE);
        assertEquals(5, FoodMenu.FOOD_SLOTS.size());
        int slot = 11;
        for (int i = 0; i < FoodMenu.CLASSIC_FOOD_COUNT; i++) {
            assertEquals(FoodType.values()[i], FoodMenu.FOOD_SLOTS.get(slot++));
        }
        assertEquals(CheeseArmorPiece.HELMET, FoodMenu.ARMOR_SLOTS.get(28));
        assertEquals(CheeseArmorPiece.CHESTPLATE, FoodMenu.ARMOR_SLOTS.get(30));
        assertEquals(CheeseArmorPiece.LEGGINGS, FoodMenu.ARMOR_SLOTS.get(32));
        assertEquals(CheeseArmorPiece.BOOTS, FoodMenu.ARMOR_SLOTS.get(34));
        assertEquals(4, FoodMenu.ARMOR_SLOTS.size());
        assertEquals(22, FoodMenu.ACCENT_A);
        assertEquals(28, FoodMenu.ACCENT_B);
        assertEquals(34, FoodMenu.ACCENT_C);
        assertEquals(40, FoodMenu.NAV_NEXT_SLOT);
        assertEquals(40, FoodMenu.NAV_BACK_SLOT);
        assertTrue(plainLines(List.of(FoodMenu.title())).contains("Tasty Treats"));
        assertEquals(NamedTextColor.WHITE, FoodMenu.title().color(), "white title on the dark chest frame");
        assertEquals("foodpack:page/burger", FoodMenu.pageModel("burger").toString());
        assertEquals("foodpack:page/cheese_helmet", FoodMenu.pageModel("cheese_helmet").toString());
        assertEquals("foodpack:page/oven", FoodMenu.pageModel("oven").toString());
        assertEquals("foodpack:page/nav_arrow", FoodMenu.pageModel("nav_arrow").toString());
        assertEquals("foodpack:result/fried_egg", FoodMenu.resultModel("fried_egg").toString());

        // Cooked dishes page: 14 dishes on two rows, the Oven and the Frying Pan below.
        assertEquals(14, FoodMenu.COOKED_SLOTS.size());
        int[] positions = {10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25};
        for (int i = 0; i < 14; i++) {
            FoodType dish = FoodType.values()[FoodMenu.CLASSIC_FOOD_COUNT + i];
            assertEquals(dish, FoodMenu.COOKED_SLOTS.get(positions[i]));
        }
        assertEquals(30, FoodMenu.OVEN_SLOT);
        assertEquals(32, FoodMenu.PAN_SLOT);
        assertFalse(FoodMenu.COOKED_SLOTS.containsKey(FoodMenu.OVEN_SLOT));
        assertFalse(FoodMenu.COOKED_SLOTS.containsKey(FoodMenu.PAN_SLOT));
        assertFalse(FoodMenu.COOKED_SLOTS.containsKey(FoodMenu.NAV_BACK_SLOT));
        assertFalse(FoodMenu.FOOD_SLOTS.containsKey(FoodMenu.NAV_NEXT_SLOT));
        assertFalse(FoodMenu.FOOD_SLOTS.containsKey(FoodMenu.ACCENT_A));
    }

    @Test
    void ovenRecipesCoverEveryCookedDish() {
        OvenRecipe[] recipes = OvenRecipe.values();
        assertEquals(14, recipes.length);
        Set<String> ids = new HashSet<>();
        Set<String> hints = new HashSet<>();
        for (int i = 0; i < recipes.length; i++) {
            OvenRecipe recipe = recipes[i];
            FoodType dish = FoodType.values()[FoodMenu.CLASSIC_FOOD_COUNT + i];
            assertEquals(dish, recipe.dish(), "recipe order must match the FoodType order");
            assertEquals(dish.id(), recipe.id());
            assertEquals(Optional.of(recipe), OvenRecipe.forDish(dish));
            assertEquals(Optional.of(recipe), OvenRecipe.byId(dish.id()));
            assertTrue(ids.add(recipe.id()), "duplicate recipe id " + recipe.id());
            assertTrue(recipe.cookSeconds() >= 4 && recipe.cookSeconds() <= 12, recipe.id() + " cook time");
            assertEquals(recipe.cookSeconds() * 1000L, recipe.cookMillis());
            assertTrue(recipe.ingredients().size() >= 1 && recipe.ingredients().size() <= OvenService.INGREDIENT_SLOTS,
                recipe.id() + " must fit the 4 ingredient slots");
            Set<String> labels = new HashSet<>();
            for (OvenRecipe.Ingredient ingredient : recipe.ingredients()) {
                assertTrue(labels.add(ingredient.label()), recipe.id() + " repeats an ingredient label");
                assertTrue(ingredient.count() >= 1);
                assertNotNull(ingredient.text());
            }
            assertTrue(hints.add(recipe.hint()), recipe.id() + " must have its own ingredient list");
            assertEquals(recipe.hint() + " (" + recipe.cookSeconds() + "s)", recipe.recipeLine());
        }
        assertEquals("1x Egg", OvenRecipe.FRIED_EGG.hint());
        assertEquals("1x Raw Porkchop", OvenRecipe.BACON.hint());
        assertEquals("2x Egg + 1x Block of Cheese", OvenRecipe.CHEESY_OMELETTE.hint());
        assertEquals("1x Egg + 1x Bread + 1x Bacon", OvenRecipe.BREAKFAST_PLATE.hint());
        assertEquals("1x Chorus Fruit + 1x Egg + 1x Sugar", OvenRecipe.CHORUS_CREPE.hint());
        assertEquals("1x Wheat + 1x Egg + 1x Sugar + 1x Sweet Berries", OvenRecipe.DONUT.hint());
        assertEquals("1x Cooked Beef + 1x Carrot + 1x Potato", OvenRecipe.STEAK_DINNER.hint());
        assertEquals("1x Raw Chicken + 1x Egg + 1x Wheat", OvenRecipe.NUGGETS.hint());
        assertEquals("1x Burger + 1x Fried Egg + 1x Bacon + 1x Grilled Cheese", OvenRecipe.GOURMET_MEAL.hint());
        assertEquals("1x Egg (4s)", OvenRecipe.FRIED_EGG.recipeLine());
        assertEquals(12, OvenRecipe.GOURMET_MEAL.cookSeconds());
        assertEquals(Material.EGG, OvenRecipe.FRIED_EGG.ingredients().get(0).material());
        assertEquals(FoodType.BLOCK_OF_CHEESE, OvenRecipe.CHEESY_OMELETTE.ingredients().get(1).food());
        assertThrows(IllegalArgumentException.class, () -> new OvenRecipe.Ingredient("Bad", null, null, 1));
        assertThrows(IllegalArgumentException.class, () -> OvenRecipe.Ingredient.vanilla(Material.EGG, "Egg", 0));
        assertThrows(IllegalArgumentException.class, () -> new OvenRecipe.Ingredient("Bad", Material.EGG, FoodType.BACON, 1));
    }

    @Test
    void cookwareTypesAreStable() {
        assertEquals(2, CookwareType.values().length);
        assertEquals("oven", CookwareType.OVEN.id());
        assertEquals("Oven", CookwareType.OVEN.displayName());
        assertEquals("pan", CookwareType.PAN.id());
        assertEquals("Frying Pan", CookwareType.PAN.displayName());
        assertEquals(Optional.of(CookwareType.OVEN), CookwareType.byId("stove"));
        assertEquals(Optional.of(CookwareType.PAN), CookwareType.byId("frying pan"));
        assertEquals(Optional.of(CookwareType.PAN), CookwareType.byId("Frying-Pan"));
        assertTrue(CookwareType.byId("spoon").isEmpty());
        assertTrue(CookwareType.byId(null).isEmpty());
        assertEquals("foodpack:cook/oven", CookwareType.OVEN.itemModelKey().toString());
        assertEquals("foodpack:cook/pan", CookwareType.PAN.itemModelKey().toString());
        assertEquals(CookwareService.MAX_STACK_SIZE, 16);
        String ovenLore = plainLines(CookwareType.OVEN.loreLines());
        assertTrue(ovenLore.contains("A cast-iron stove with a glowing oven door."));
        assertTrue(ovenLore.contains("Right-click the Oven with a Frying Pan"));
        String panLore = plainLines(CookwareType.PAN.loreLines());
        assertTrue(panLore.contains("Shift-right-click the Oven to take the pan back."));
    }

    @Test
    void ovenGeometryAndMenuConstants() {
        assertEquals(0.9F, OvenService.HITBOX_WIDTH, 1.0e-6F);
        assertEquals(1.0F, OvenService.HITBOX_HEIGHT, 1.0e-6F);
        assertEquals(1.5F, OvenService.PAN_DISPLAY_OFFSET, 1.0e-6F);
        assertEquals(1.0, OvenService.COOKTOP_HEIGHT, 1.0e-9);
        assertEquals(4, OvenService.INGREDIENT_SLOTS);
        assertEquals("foodpack:cook/oven", OvenService.OVEN_MODEL);
        assertEquals("foodpack:cook/pan", OvenService.PAN_MODEL);
        assertEquals("oven", OvenService.OVEN_MARKER_VALUE);
        assertEquals("foodpack:cook/oven", OvenService.ovenModelKey().toString());
        assertEquals("foodpack:cook/pan", OvenService.panModelKey().toString());
        // The pan display must put the model base exactly on the cooktop.
        assertEquals(OvenService.COOKTOP_HEIGHT, OvenService.PAN_DISPLAY_OFFSET - 0.5, 1.0e-9);

        assertEquals(0.0F, OvenService.snapYaw(10.0F), 1.0e-6F);
        assertEquals(90.0F, OvenService.snapYaw(100.0F), 1.0e-6F);
        assertEquals(270.0F, OvenService.snapYaw(-100.0F), 1.0e-6F);
        assertEquals(180.0F, OvenService.snapYaw(170.0F), 1.0e-6F);
        assertEquals(0.0F, OvenService.snapYaw(350.0F), 1.0e-6F);
        // Player facing north (yaw 180) places an oven whose door faces south (yaw 0).
        assertEquals(0.0F, OvenService.facingYaw(180.0F), 1.0e-6F);
        assertEquals(90.0F, OvenService.facingYaw(-90.0F), 1.0e-6F);
        assertEquals(180.0F, OvenService.facingYaw(0.0F), 1.0e-6F);
        assertEquals(270.0F, OvenService.facingYaw(90.0F), 1.0e-6F);

        assertEquals(27, CookMenu.SIZE);
        assertEquals(4, CookMenu.INGREDIENT_SLOTS.length);
        assertEquals(11, CookMenu.INGREDIENT_SLOTS[0]);
        assertEquals(12, CookMenu.INGREDIENT_SLOTS[1]);
        assertEquals(20, CookMenu.INGREDIENT_SLOTS[2]);
        assertEquals(21, CookMenu.INGREDIENT_SLOTS[3]);
        assertEquals(13, CookMenu.FLAME_SLOT);
        assertEquals(14, CookMenu.ARROW_SLOT);
        assertEquals(15, CookMenu.RESULT_SLOT);
        assertEquals(22, CookMenu.PAN_SLOT);
        assertEquals(23, CookMenu.COOK_SLOT);
        assertEquals(25, CookMenu.RECIPE_BOOK_SLOT);
        assertEquals(0, CookMenu.ingredientIndex(CookMenu.INGREDIENT_SLOTS[0]));
        assertEquals(-1, CookMenu.ingredientIndex(CookMenu.COOK_SLOT));
        assertEquals(3, CookMenu.ingredientIndex(21));
        assertEquals(-1, CookMenu.ingredientIndex(CookMenu.RESULT_SLOT));
        assertEquals("flame_0", CookMenu.flameTile(50, OvenService.State.IDLE));
        assertEquals("flame_1", CookMenu.flameTile(0, OvenService.State.COOKING));
        assertEquals("flame_2", CookMenu.flameTile(50, OvenService.State.COOKING));
        assertEquals("flame_3", CookMenu.flameTile(90, OvenService.State.COOKING));
        assertEquals("flame_3", CookMenu.flameTile(100, OvenService.State.DONE));
        assertEquals("arrow_0", CookMenu.arrowTile(50, OvenService.State.IDLE));
        assertEquals("arrow_0", CookMenu.arrowTile(0, OvenService.State.COOKING));
        assertEquals("arrow_1", CookMenu.arrowTile(25, OvenService.State.COOKING));
        assertEquals("arrow_2", CookMenu.arrowTile(50, OvenService.State.COOKING));
        assertEquals("arrow_3", CookMenu.arrowTile(75, OvenService.State.COOKING));
        assertEquals("arrow_4", CookMenu.arrowTile(100, OvenService.State.DONE));
        assertEquals("□□□□□□□□□□ 0%", CookMenu.progressBar(0));
        assertEquals("■■■■■□□□□□ 50%", CookMenu.progressBar(50));
        assertEquals("■■■■■■■■■■ 100%", CookMenu.progressBar(100));
        assertEquals("■□□□□□□□□□ 5%", CookMenu.progressBar(5));
        assertEquals("1 second left", CookMenu.secondsLeft(1L));
        assertEquals("1 second left", CookMenu.secondsLeft(1000L));
        assertEquals("2 seconds left", CookMenu.secondsLeft(1001L));
        assertEquals("0 seconds left", CookMenu.secondsLeft(0L));
        assertTrue(plainLines(List.of(CookMenu.title())).contains("Oven"));
        assertEquals(NamedTextColor.WHITE, CookMenu.title().color(), "white title on the dark chest frame");
        assertEquals("slot", CookMenu.EMPTY_TILE);
        assertEquals("result", CookMenu.RESULT_TILE);

        assertEquals(54, RecipeBookMenu.SIZE);
        assertEquals(40, RecipeBookMenu.BACK_SLOT);
        assertEquals(28, RecipeBookMenu.ACCENT_A);
        assertEquals(34, RecipeBookMenu.ACCENT_B);
        assertEquals(14, RecipeBookMenu.RECIPE_SLOTS.length);
        for (int i = 0; i < OvenRecipe.values().length; i++) {
            assertEquals(OvenRecipe.values()[i], RecipeBookMenu.recipeAt(RecipeBookMenu.RECIPE_SLOTS[i]));
        }
        assertEquals(null, RecipeBookMenu.recipeAt(RecipeBookMenu.BACK_SLOT));
        assertEquals(null, RecipeBookMenu.recipeAt(-1));
        assertTrue(plainLines(List.of(RecipeBookMenu.title())).contains("Recipe Book"));
        assertEquals(NamedTextColor.WHITE, RecipeBookMenu.title().color(), "white title on the dark chest frame");
    }

    private static String plainLines(List<Component> components) {
        StringBuilder builder = new StringBuilder();
        for (Component component : components) {
            plain(component, builder);
            builder.append('\n');
        }
        return builder.toString();
    }

    private static void plain(Component component, StringBuilder builder) {
        if (component instanceof TextComponent text) {
            builder.append(text.content());
        }
        for (Component child : component.children()) {
            plain(child, builder);
        }
    }
}
