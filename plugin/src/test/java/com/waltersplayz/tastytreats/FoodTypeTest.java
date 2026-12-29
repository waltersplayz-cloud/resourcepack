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
        assertEquals(5, FoodType.values().length);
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
        assertEquals(9, RecipeService.hints().size());
        for (FoodType type : FoodType.values()) {
            assertNotNull(RecipeService.hints().get(type.id()), "missing recipe hint for " + type.id());
        }
        for (CheeseArmorPiece piece : CheeseArmorPiece.values()) {
            assertNotNull(RecipeService.hints().get(piece.id()), "missing recipe hint for " + piece.id());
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
        for (FoodType type : FoodType.values()) {
            assertEquals(type, FoodMenu.FOOD_SLOTS.get(slot++));
        }
        assertEquals(CheeseArmorPiece.HELMET, FoodMenu.ARMOR_SLOTS.get(28));
        assertEquals(CheeseArmorPiece.CHESTPLATE, FoodMenu.ARMOR_SLOTS.get(30));
        assertEquals(CheeseArmorPiece.LEGGINGS, FoodMenu.ARMOR_SLOTS.get(32));
        assertEquals(CheeseArmorPiece.BOOTS, FoodMenu.ARMOR_SLOTS.get(34));
        assertEquals(4, FoodMenu.ARMOR_SLOTS.size());
        assertEquals(22, FoodMenu.ACCENT_A);
        assertEquals(40, FoodMenu.ACCENT_B);
        assertTrue(plainLines(List.of(FoodMenu.title())).contains("TASTY TREATS"));
        assertTrue(plainLines(List.of(FoodMenu.title())).contains("Menu"));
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
