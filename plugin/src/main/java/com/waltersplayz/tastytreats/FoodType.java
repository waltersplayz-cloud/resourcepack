package com.waltersplayz.tastytreats;

import io.papermc.paper.datacomponent.item.consumable.ItemUseAnimation;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Optional;
import java.util.Set;
import net.kyori.adventure.key.Key;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;

/**
 * Everything that makes one custom food different from another.
 *
 * <p>Speed values are multipliers applied to the player's movement speed
 * attribute. For example {@code -0.25} means 25% slower and {@code 0.35}
 * means 35% faster. Scale bonuses and health bonuses are added to the
 * matching player attributes. The lore and chat summary are generated from
 * these values so the numbers cannot drift apart.</p>
 *
 * <p>{@link #BLOCK_OF_CHEESE} is a placeable food: it is placed in the world
 * like cake and eaten one slice at a time. Its nutrition and saturation are
 * the values for one slice, and its item has no food or consumable component.</p>
 */
public enum FoodType {
    BURGER(
        "burger",
        "Burger",
        TextColor.color(0xFFB347),
        "A stacked burger that makes you huge.",
        "When eaten:",
        10, 12.0F,
        1.8F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.35, -0.25, 8.0, false,
        Set.of("hamburger", "cheeseburger")
    ),
    ORANGE_JUICE(
        "orange_juice",
        "Orange Juice",
        TextColor.color(0xFF9F43),
        "Bright, zesty, freshly squeezed.",
        "When drunk:",
        4, 3.0F,
        1.6F, ItemUseAnimation.DRINK, "item.honey_bottle.drink", false,
        -0.30, 0.35, 0.0, false,
        Set.of("orangejuice", "oj", "juice")
    ),
    GRILLED_CHEESE(
        "grilled_cheese",
        "Grilled Cheese",
        TextColor.color(0xFFD66B),
        "Golden toast with gooey melted cheese.",
        "When eaten:",
        8, 10.0F,
        2.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, -0.35, 0.0, true,
        Set.of("grilledcheese", "cheese", "toastie", "grilled_toast")
    ),
    MOZZARELLA_STICKS(
        "mozzarella_sticks",
        "Mozzarella Sticks",
        TextColor.color(0xFFC85A),
        "Crispy golden sticks with stretchy melted cheese.",
        "When eaten:",
        6, 8.0F,
        1.2F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.20, 4.0, false,
        Set.of("mozzarella_stick", "mozzarella", "mozz_sticks", "cheese_sticks")
    ),
    BLOCK_OF_CHEESE(
        "block_of_cheese",
        "Block of Cheese",
        TextColor.color(0xFFD83D),
        "A whole block of cheese. Place it, then eat it slice by slice like cake.",
        "Each slice (7 per block):",
        2, 2.0F,
        1.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, -0.40, 12.0, false,
        Set.of("cheese_block", "blockcheese", "cheeseblock")
    ),
    FRIED_EGG(
        "fried_egg",
        "Fried Egg",
        TextColor.color(0xFFE066),
        "A sunny-side-up egg with crisp golden edges.",
        "When eaten:",
        6, 6.0F,
        1.2F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.10, 2.0, false,
        Set.of("egg", "sunny_egg", "fried_eggs")
    ),
    BACON(
        "bacon",
        "Bacon",
        TextColor.color(0xE8633A),
        "Smoky, crispy strips straight from the pan.",
        "When eaten:",
        6, 8.0F,
        1.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.15, 2.0, false,
        Set.of("crispy_bacon", "bacon_strips")
    ),
    CHEESY_OMELETTE(
        "cheesy_omelette",
        "Cheesy Omelette",
        TextColor.color(0xFFD23F),
        "A fluffy omelette folded with melted cheese.",
        "When eaten:",
        10, 12.0F,
        1.8F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.20, 4.0, false,
        Set.of("omelette", "omelet", "cheese_omelette")
    ),
    BREAKFAST_PLATE(
        "breakfast_plate",
        "Breakfast Plate",
        TextColor.color(0xFFC85A),
        "Egg, crispy bacon and golden toast on one plate.",
        "When eaten:",
        12, 14.0F,
        2.2F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.15, 4.0, false,
        Set.of("breakfast", "full_breakfast", "eggs_and_bacon")
    ),
    PANCAKES(
        "pancakes",
        "Pancakes",
        TextColor.color(0xF2B45C),
        "A warm stack of fluffy pancakes.",
        "When eaten:",
        9, 10.0F,
        1.8F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.20, 0.0, false,
        Set.of("pancake", "flapjacks")
    ),
    CHORUS_CREPE(
        "chorus_crepe",
        "Chorus Crepe",
        TextColor.color(0xC48BFF),
        "A violet crepe folded with sweet chorus fruit.",
        "When eaten:",
        10, 12.0F,
        1.8F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.20, 2.0, true,
        Set.of("crepe", "chorus_crepes", "ender_crepe")
    ),
    DONUT(
        "donut",
        "Donut",
        TextColor.color(0xFF8FC7),
        "A soft donut with pink berry glaze and sprinkles.",
        "When eaten:",
        9, 10.0F,
        1.6F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.20, 2.0, false,
        Set.of("doughnut", "donuts", "doughnuts")
    ),
    FISH_AND_CHIPS(
        "fish_and_chips",
        "Fish and Chips",
        TextColor.color(0xE8B25A),
        "Battered fish with chunky chips.",
        "When eaten:",
        12, 14.0F,
        2.2F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.10, 4.0, false,
        Set.of("fishandchips", "fish_n_chips")
    ),
    SEARED_SALMON(
        "seared_salmon",
        "Seared Salmon",
        TextColor.color(0xFF8A70),
        "Salmon glazed with sweet berries.",
        "When eaten:",
        10, 12.0F,
        2.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.10, 0.0, true,
        Set.of("salmon", "grilled_salmon", "berry_salmon")
    ),
    STEAK_DINNER(
        "steak_dinner",
        "Steak Dinner",
        TextColor.color(0xE0784A),
        "A seared steak with roast carrots and potatoes.",
        "When eaten:",
        14, 16.0F,
        2.6F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.0, 8.0, true,
        Set.of("steak", "steak_and_potatoes", "beef_dinner")
    ),
    NUGGETS(
        "nuggets",
        "Chicken Nuggets",
        TextColor.color(0xF0B95A),
        "Crispy golden chicken nuggets, hot from the pan.",
        "When eaten:",
        10, 11.0F,
        1.8F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.10, 2.0, false,
        Set.of("nugget", "chicken_nuggets", "chicken_nugget")
    ),
    VEGGIE_STIR_FRY(
        "veggie_stir_fry",
        "Veggie Stir-Fry",
        TextColor.color(0x8FD14F),
        "A quick pan of crisp garden vegetables.",
        "When eaten:",
        8, 8.0F,
        1.6F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, 0.25, 0.0, false,
        Set.of("stir_fry", "stirfry", "veggie_stirfry")
    ),
    LOADED_FRIES(
        "loaded_fries",
        "Loaded Fries",
        TextColor.color(0xFFC84A),
        "Crispy fries piled with cheese and bacon.",
        "When eaten:",
        12, 14.0F,
        2.2F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.20, -0.10, 2.0, false,
        Set.of("cheesy_fries", "cheesy_bacon_fries", "bacon_fries")
    ),
    GOURMET_MEAL(
        "gourmet_meal",
        "Gourmet Meal",
        TextColor.color(0xFFD75E),
        "The chef's crowning plate: a full feast in one dish.",
        "When eaten:",
        20, 20.0F,
        3.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.40, 0.25, 10.0, true,
        Set.of("gourmet", "gourmet_dish", "feast")
    );

    private final String id;
    private final String displayName;
    private final TextColor color;
    private final String flavor;
    private final String whenLabel;
    private final int nutrition;
    private final float saturation;
    private final float consumeSeconds;
    private final ItemUseAnimation animation;
    private final String soundId;
    private final boolean consumeParticles;
    private final double scaleBonus;
    private final double speedMultiplier;
    private final double healthBonus;
    private final boolean regenerates;
    private final Set<String> aliases;

    FoodType(
        String id,
        String displayName,
        TextColor color,
        String flavor,
        String whenLabel,
        int nutrition,
        float saturation,
        float consumeSeconds,
        ItemUseAnimation animation,
        String soundId,
        boolean consumeParticles,
        double scaleBonus,
        double speedMultiplier,
        double healthBonus,
        boolean regenerates,
        Set<String> aliases
    ) {
        this.id = id;
        this.displayName = displayName;
        this.color = color;
        this.flavor = flavor;
        this.whenLabel = whenLabel;
        this.nutrition = nutrition;
        this.saturation = saturation;
        this.consumeSeconds = consumeSeconds;
        this.animation = animation;
        this.soundId = soundId;
        this.consumeParticles = consumeParticles;
        this.scaleBonus = scaleBonus;
        this.speedMultiplier = speedMultiplier;
        this.healthBonus = healthBonus;
        this.regenerates = regenerates;
        this.aliases = Set.copyOf(aliases);
    }

    /** The id stored in custom_model_data and custom_data, for example {@code burger}. */
    public String id() {
        return id;
    }

    public String displayName() {
        return displayName;
    }

    public TextColor color() {
        return color;
    }

    public int nutrition() {
        return nutrition;
    }

    public float saturation() {
        return saturation;
    }

    public float consumeSeconds() {
        return consumeSeconds;
    }

    public ItemUseAnimation animation() {
        return animation;
    }

    public Key soundKey() {
        return Key.key("minecraft", soundId);
    }

    public boolean consumeParticles() {
        return consumeParticles;
    }

    public double scaleBonus() {
        return scaleBonus;
    }

    public double speedMultiplier() {
        return speedMultiplier;
    }

    public double healthBonus() {
        return healthBonus;
    }

    public boolean regenerates() {
        return regenerates;
    }

    /**
     * True when this food is placed in the world and eaten in slices, like cake.
     * A placeable food item has no food or consumable component; its nutrition
     * and saturation values apply to each slice.
     */
    public boolean placeable() {
        return this == BLOCK_OF_CHEESE;
    }

    public Component displayNameComponent() {
        return Component.text(displayName, color).decoration(TextDecoration.ITALIC, false);
    }

    /** A short, lower-case summary used in chat messages and command output. */
    public String summary() {
        List<String> parts = new ArrayList<>();
        if (scaleBonus != 0.0) {
            parts.add(percent(scaleBonus) + " size");
        }
        if (speedMultiplier != 0.0) {
            parts.add(percent(speedMultiplier) + " speed");
        }
        if (healthBonus != 0.0) {
            parts.add("+" + number(healthBonus) + " max health");
        }
        if (regenerates) {
            parts.add("Regeneration I");
        }
        return String.join(", ", parts);
    }

    /** The full tooltip text shown on items made by the plugin. */
    public List<Component> loreLines() {
        List<Component> lines = new ArrayList<>();
        lines.add(Component.text(flavor, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, true));
        lines.add(Component.empty());
        lines.add(Component.text(whenLabel, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false));
        for (LoreLine line : effectLines()) {
            lines.add(Component.text(line.text(), line.color()).decoration(TextDecoration.ITALIC, false));
        }
        lines.add(Component.text("Duration: " + FoodService.formatDuration(FoodService.DURATION_MILLIS), NamedTextColor.GOLD)
            .decoration(TextDecoration.ITALIC, false));
        lines.add(Component.empty());
        lines.add(Component.text("Only one food effect at a time.", NamedTextColor.DARK_GRAY)
            .decoration(TextDecoration.ITALIC, true));
        return List.copyOf(lines);
    }

    public static Optional<FoodType> byId(String input) {
        if (input == null || input.isBlank()) {
            return Optional.empty();
        }
        String normalized = input.trim().toLowerCase(Locale.ROOT).replace('-', '_').replace(' ', '_');
        for (FoodType type : values()) {
            if (type.id.equals(normalized) || type.aliases.contains(normalized)) {
                return Optional.of(type);
            }
        }
        return Optional.empty();
    }

    private List<LoreLine> effectLines() {
        List<LoreLine> lines = new ArrayList<>();
        if (scaleBonus != 0.0) {
            lines.add(new LoreLine(percent(scaleBonus) + " Size", NamedTextColor.GREEN));
        }
        if (speedMultiplier != 0.0) {
            NamedTextColor lineColor = speedMultiplier < 0.0 ? NamedTextColor.RED : NamedTextColor.GREEN;
            lines.add(new LoreLine(percent(speedMultiplier) + " Movement Speed", lineColor));
        }
        if (healthBonus != 0.0) {
            lines.add(new LoreLine(
                "+" + number(healthBonus) + " Max Health (" + number(healthBonus / 2.0) + " hearts)",
                NamedTextColor.GREEN
            ));
        }
        if (regenerates) {
            lines.add(new LoreLine("Regeneration I", NamedTextColor.GREEN));
        }
        return lines;
    }

    private static String percent(double fraction) {
        long value = Math.round(fraction * 100.0);
        return (value >= 0 ? "+" : "") + value + "%";
    }

    private static String number(double value) {
        if (value == Math.rint(value)) {
            return Long.toString((long) value);
        }
        return BigDecimal.valueOf(value).stripTrailingZeros().toPlainString();
    }

    private record LoreLine(String text, TextColor color) {
    }
}
