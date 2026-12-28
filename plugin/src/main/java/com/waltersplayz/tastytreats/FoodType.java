package com.waltersplayz.tastytreats;

import io.papermc.paper.datacomponent.item.consumable.ItemUseAnimation;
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
 * matching player attributes.</p>
 */
public enum FoodType {
    BURGER(
        "burger",
        "Burger",
        TextColor.color(0xFFB347),
        "A stacked burger that makes you huge.",
        "When eaten:",
        List.of(
            new EffectLine("+35% Size", NamedTextColor.GREEN),
            new EffectLine("-25% Movement Speed", NamedTextColor.RED),
            new EffectLine("+8 Max Health (4 hearts)", NamedTextColor.GREEN)
        ),
        "+35% size, -25% speed, +8 max health",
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
        List.of(
            new EffectLine("-30% Size", NamedTextColor.GREEN),
            new EffectLine("+35% Movement Speed", NamedTextColor.GREEN)
        ),
        "-30% size, +35% speed",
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
        List.of(
            new EffectLine("-35% Movement Speed", NamedTextColor.RED),
            new EffectLine("Regeneration I", NamedTextColor.GREEN)
        ),
        "-35% speed, Regeneration I",
        8, 10.0F,
        2.0F, ItemUseAnimation.EAT, "entity.generic.eat", true,
        0.0, -0.35, 0.0, true,
        Set.of("grilledcheese", "cheese", "toastie", "grilled_toast")
    );

    private final String id;
    private final String displayName;
    private final TextColor color;
    private final String flavor;
    private final String whenLabel;
    private final List<EffectLine> effectLines;
    private final String summary;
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
        List<EffectLine> effectLines,
        String summary,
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
        this.effectLines = List.copyOf(effectLines);
        this.summary = summary;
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

    public String summary() {
        return summary;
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

    public Component displayNameComponent() {
        return Component.text(displayName, color).decoration(TextDecoration.ITALIC, false);
    }

    /** The full tooltip text shown on items made by the plugin. */
    public List<Component> loreLines() {
        List<Component> lines = new ArrayList<>();
        lines.add(Component.text(flavor, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, true));
        lines.add(Component.empty());
        lines.add(Component.text(whenLabel, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false));
        for (EffectLine line : effectLines) {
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

    public record EffectLine(String text, TextColor color) {
    }
}
