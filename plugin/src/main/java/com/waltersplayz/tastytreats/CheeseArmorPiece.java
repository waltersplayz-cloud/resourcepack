package com.waltersplayz.tastytreats;

import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Registry;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.EquipmentSlotGroup;

/**
 * One piece of the Cheese Armor set, the best armor in the world.
 *
 * <p>Each piece keeps the diamond armor base item, then replaces its stats,
 * enchantments, and worn texture with cheese versions. The armor, toughness,
 * and knockback resistance values are added to the player while the piece is
 * worn. Wearing all four pieces also gives Resistance II and Fire Resistance
 * through {@link ArmorService}.</p>
 *
 * <p>Enchantments are stored as registry keys so this enum can be loaded and
 * tested without a running server. They are resolved when the item is built.</p>
 */
public enum CheeseArmorPiece {
    HELMET(
        "cheese_helmet",
        "Cheese Helmet",
        "A golden cheese crown with a holey dome.",
        Material.DIAMOND_HELMET,
        EquipmentSlot.HEAD,
        EquipmentSlotGroup.HEAD,
        5.0,
        4.0,
        0.25,
        Map.of("respiration", 3, "aqua_affinity", 1),
        Set.of("helmet", "head", "cheese_head")
    ),
    CHESTPLATE(
        "cheese_chestplate",
        "Cheese Chestplate",
        "A thick slab of cheese armor.",
        Material.DIAMOND_CHESTPLATE,
        EquipmentSlot.CHEST,
        EquipmentSlotGroup.CHEST,
        11.0,
        7.0,
        0.25,
        Map.of("thorns", 3),
        Set.of("chestplate", "chest_plate", "chest", "cheese_chest")
    ),
    LEGGINGS(
        "cheese_leggings",
        "Cheese Leggings",
        "Stretchy, melty cheese leggings.",
        Material.DIAMOND_LEGGINGS,
        EquipmentSlot.LEGS,
        EquipmentSlotGroup.LEGS,
        9.0,
        5.0,
        0.25,
        Map.of("swift_sneak", 3),
        Set.of("leggings", "legs", "pants", "cheese_legs")
    ),
    BOOTS(
        "cheese_boots",
        "Cheese Boots",
        "Cheesy boots with a sturdy rind.",
        Material.DIAMOND_BOOTS,
        EquipmentSlot.FEET,
        EquipmentSlotGroup.FEET,
        5.0,
        4.0,
        0.25,
        Map.of("feather_falling", 4, "depth_strider", 3, "soul_speed", 3),
        Set.of("boots", "boot", "feet", "cheese_boot")
    );

    private static final TextColor NAME_COLOR = TextColor.color(0xFFD84A);

    private final String id;
    private final String displayName;
    private final String flavor;
    private final Material material;
    private final EquipmentSlot slot;
    private final EquipmentSlotGroup slotGroup;
    private final double armor;
    private final double toughness;
    private final double knockbackResistance;
    private final Map<String, Integer> enchantmentLevels;
    private final Set<String> aliases;

    CheeseArmorPiece(
        String id,
        String displayName,
        String flavor,
        Material material,
        EquipmentSlot slot,
        EquipmentSlotGroup slotGroup,
        double armor,
        double toughness,
        double knockbackResistance,
        Map<String, Integer> extraEnchantments,
        Set<String> aliases
    ) {
        this.id = id;
        this.displayName = displayName;
        this.flavor = flavor;
        this.material = material;
        this.slot = slot;
        this.slotGroup = slotGroup;
        this.armor = armor;
        this.toughness = toughness;
        this.knockbackResistance = knockbackResistance;
        this.aliases = Set.copyOf(aliases);

        Map<String, Integer> allEnchantments = new LinkedHashMap<>();
        allEnchantments.put("protection", 4);
        allEnchantments.put("unbreaking", 3);
        allEnchantments.put("mending", 1);
        allEnchantments.putAll(extraEnchantments);
        this.enchantmentLevels = Collections.unmodifiableMap(allEnchantments);
    }

    /** The id stored in custom_model_data and custom_data, for example {@code cheese_helmet}. */
    public String id() {
        return id;
    }

    public String displayName() {
        return displayName;
    }

    public Material material() {
        return material;
    }

    public EquipmentSlot slot() {
        return slot;
    }

    public EquipmentSlotGroup slotGroup() {
        return slotGroup;
    }

    public double armor() {
        return armor;
    }

    public double toughness() {
        return toughness;
    }

    public double knockbackResistance() {
        return knockbackResistance;
    }

    /**
     * Enchantment keys and levels for this piece, including Protection IV,
     * Unbreaking III, and Mending I. Keys are paths in the {@code minecraft}
     * namespace, such as {@code protection}.
     */
    public Map<String, Integer> enchantmentLevels() {
        return enchantmentLevels;
    }

    /** Resolves {@link #enchantmentLevels()} to live enchantments. Needs a running server. */
    public Map<Enchantment, Integer> enchantments() {
        Map<Enchantment, Integer> resolved = new LinkedHashMap<>();
        for (Map.Entry<String, Integer> entry : enchantmentLevels.entrySet()) {
            Enchantment enchantment = Registry.ENCHANTMENT.get(NamespacedKey.minecraft(entry.getKey()));
            if (enchantment != null) {
                resolved.put(enchantment, entry.getValue());
            }
        }
        return Collections.unmodifiableMap(resolved);
    }

    public Component displayNameComponent() {
        return Component.text(displayName, NAME_COLOR).decoration(TextDecoration.ITALIC, false);
    }

    /** A short, lower-case summary used in chat messages and command output. */
    public String summary() {
        return "Armor +" + number(armor)
            + ", Toughness +" + number(toughness)
            + ", Knockback Resistance +" + number(knockbackResistance);
    }

    /** The full tooltip text shown on items made by the plugin. */
    public List<Component> loreLines() {
        List<Component> lines = new ArrayList<>();
        lines.add(Component.text(flavor, NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, true));
        lines.add(Component.empty());
        lines.add(Component.text("Full set bonus:", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false));
        lines.add(Component.text("Resistance II", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false));
        lines.add(Component.text("Fire Resistance", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false));
        lines.add(Component.empty());
        lines.add(Component.text("The best armor in the world.", NamedTextColor.DARK_GRAY)
            .decoration(TextDecoration.ITALIC, true));
        return List.copyOf(lines);
    }

    public static Optional<CheeseArmorPiece> byId(String input) {
        if (input == null || input.isBlank()) {
            return Optional.empty();
        }
        String normalized = input.trim().toLowerCase(Locale.ROOT).replace('-', '_').replace(' ', '_');
        for (CheeseArmorPiece piece : values()) {
            if (piece.id.equals(normalized) || piece.aliases.contains(normalized)) {
                return Optional.of(piece);
            }
        }
        return Optional.empty();
    }

    private static String number(double value) {
        if (value == Math.rint(value)) {
            return Long.toString((long) value);
        }
        return BigDecimal.valueOf(value).stripTrailingZeros().toPlainString();
    }
}
