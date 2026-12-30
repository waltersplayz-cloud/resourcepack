package com.waltersplayz.tastytreats;

import java.util.List;
import java.util.Locale;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.NamespacedKey;

/**
 * The two cooking tools: the placeable Oven and the Frying Pan that sits on top of it.
 *
 * <p>Both are paper items with an {@code item_model} component, a custom name, lore
 * and a custom data marker. {@link OvenService} turns them into placed displays.</p>
 */
public enum CookwareType {
    OVEN(
        "oven",
        "Oven",
        TextColor.color(0xFF9A3C),
        "foodpack:cook/oven",
        "A cast-iron stove with a glowing oven door.",
        List.of(
            "Place it on top of a solid block.",
            "Right-click the Oven with a Frying Pan to set the pan on top.",
            "Then right-click the Oven with an empty hand to open the cooking menu."
        ),
        Set.of("stove", "cooker", "range")
    ),
    PAN(
        "pan",
        "Frying Pan",
        TextColor.color(0xD8DCE4),
        "foodpack:cook/pan",
        "A heavy frying pan that sits on top of the Oven.",
        List.of(
            "Right-click a placed Oven while holding the pan to set it on top.",
            "Shift-right-click the Oven to take the pan back."
        ),
        Set.of("frying_pan", "fryingpan", "skillet")
    );

    private final String id;
    private final String displayName;
    private final TextColor color;
    private final String itemModel;
    private final String flavor;
    private final List<String> usageLines;
    private final Set<String> aliases;

    CookwareType(String id, String displayName, TextColor color, String itemModel, String flavor, List<String> usageLines, Set<String> aliases) {
        this.id = id;
        this.displayName = displayName;
        this.color = color;
        this.itemModel = itemModel;
        this.flavor = flavor;
        this.usageLines = List.copyOf(usageLines);
        this.aliases = Set.copyOf(aliases);
    }

    /** The id stored in custom data, for example {@code oven}. */
    public String id() {
        return id;
    }

    public String displayName() {
        return displayName;
    }

    public TextColor color() {
        return color;
    }

    /** The item model id from the resource pack, for example {@code foodpack:cook/oven}. */
    public NamespacedKey itemModelKey() {
        return Objects.requireNonNull(NamespacedKey.fromString(itemModel), "item model " + itemModel);
    }

    public String flavor() {
        return flavor;
    }

    public List<String> usageLines() {
        return usageLines;
    }

    public Component displayNameComponent() {
        return Component.text(displayName, color).decoration(TextDecoration.ITALIC, false);
    }

    /** Tooltip lines shown on items made by the plugin. */
    public List<Component> loreLines() {
        java.util.ArrayList<Component> lines = new java.util.ArrayList<>();
        lines.add(Component.text(flavor, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, true));
        lines.add(Component.empty());
        for (String line : usageLines) {
            lines.add(Component.text(line, NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false));
        }
        return List.copyOf(lines);
    }

    public static Optional<CookwareType> byId(String input) {
        if (input == null || input.isBlank()) {
            return Optional.empty();
        }
        String normalized = input.trim().toLowerCase(Locale.ROOT).replace('-', '_').replace(' ', '_');
        for (CookwareType type : values()) {
            if (type.id.equals(normalized) || type.aliases.contains(normalized)) {
                return Optional.of(type);
            }
        }
        return Optional.empty();
    }
}
