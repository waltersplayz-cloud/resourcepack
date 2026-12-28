package com.waltersplayz.tastytreats;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.Optional;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.TextComponent;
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

        assertEquals(Optional.of(FoodType.BURGER), FoodType.byId("Hamburger"));
        assertEquals(Optional.of(FoodType.ORANGE_JUICE), FoodType.byId("orange-juice"));
        assertEquals(Optional.of(FoodType.ORANGE_JUICE), FoodType.byId("OJ"));
        assertEquals(Optional.of(FoodType.GRILLED_CHEESE), FoodType.byId("grilled cheese"));
        assertEquals(Optional.of(FoodType.GRILLED_CHEESE), FoodType.byId("grilled_cheese"));
        assertTrue(FoodType.byId("pizza").isEmpty());
        assertTrue(FoodType.byId(null).isEmpty());
        assertTrue(FoodType.byId("  ").isEmpty());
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
