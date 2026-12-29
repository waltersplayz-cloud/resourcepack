package com.waltersplayz.tastytreats;

import io.papermc.paper.datacomponent.DataComponentTypes;
import io.papermc.paper.datacomponent.item.CustomModelData;
import io.papermc.paper.datacomponent.item.Equippable;
import io.papermc.paper.datacomponent.item.ItemAttributeModifiers;
import io.papermc.paper.datacomponent.item.ItemEnchantments;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;
import net.kyori.adventure.key.Key;
import org.bukkit.Bukkit;
import org.bukkit.NamespacedKey;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeModifier;
import org.bukkit.attribute.AttributeModifier.Operation;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.PlayerInventory;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;

/**
 * Builds the Cheese Armor items and manages the full set bonus.
 *
 * <p>Each piece is a diamond armor item replaced with cheese stats, maximum
 * enchantments, an unbreakable component, a custom model, and a custom worn
 * texture. The armor, toughness, and knockback resistance values live on the
 * items, so the game adds them while a piece is worn and removes them when it
 * is taken off. Wearing all four genuine pieces also gives Resistance II and
 * Fire Resistance. Those two effects are applied with a 20-second duration
 * and renewed only when about 10 seconds remain, so the client HUD timer and
 * effect packets stay steady. They are removed when the set is broken. A
 * stronger or clearly longer potion effect from another source is left alone.</p>
 */
public final class ArmorService {

    public static final Key EQUIPMENT_ASSET = Key.key("foodpack", "cheese");
    static final int BONUS_DURATION_TICKS = 400;
    static final int BONUS_RENEW_BELOW_TICKS = 200;
    static final long BONUS_MATCH_TOLERANCE_TICKS = 20L;
    static final int RESISTANCE_AMPLIFIER = 1;
    static final int FIRE_RESISTANCE_AMPLIFIER = 0;

    private static final String NAMESPACE = "tastytreats";
    private static final NamespacedKey ITEM_ARMOR_KEY = new NamespacedKey(NAMESPACE, "armor");

    private final Map<UUID, Set<PotionEffectType>> ownedBonuses = new HashMap<>();

    /** Creates one piece of Cheese Armor. The item is always a single item. */
    public ItemStack createItem(CheeseArmorPiece piece) {
        Objects.requireNonNull(piece, "piece");
        ItemStack item = new ItemStack(piece.material(), 1);

        item.setData(
            DataComponentTypes.CUSTOM_MODEL_DATA,
            CustomModelData.customModelData().addString(piece.id()).build()
        );
        // Diamond armor already stacks to 1, so no max_stack_size override is needed.
        item.setData(DataComponentTypes.UNBREAKABLE);
        item.setData(
            DataComponentTypes.ATTRIBUTE_MODIFIERS,
            ItemAttributeModifiers.itemAttributes()
                .addModifier(Attribute.ARMOR, modifier(piece, "armor", piece.armor()), piece.slotGroup())
                .addModifier(Attribute.ARMOR_TOUGHNESS, modifier(piece, "toughness", piece.toughness()), piece.slotGroup())
                .addModifier(
                    Attribute.KNOCKBACK_RESISTANCE,
                    modifier(piece, "knockback", piece.knockbackResistance()),
                    piece.slotGroup()
                )
                .build()
        );

        ItemEnchantments.Builder enchantments = ItemEnchantments.itemEnchantments();
        piece.enchantments().forEach(enchantments::add);
        item.setData(DataComponentTypes.ENCHANTMENTS, enchantments.build());

        Equippable equippable = item.getData(DataComponentTypes.EQUIPPABLE);
        if (equippable != null) {
            item.setData(DataComponentTypes.EQUIPPABLE, equippable.toBuilder().assetId(EQUIPMENT_ASSET).build());
        }

        item.editMeta(meta -> {
            meta.customName(piece.displayNameComponent());
            meta.lore(piece.loreLines());
        });
        item.editPersistentDataContainer(pdc -> pdc.set(ITEM_ARMOR_KEY, PersistentDataType.STRING, piece.id()));
        return item;
    }

    /**
     * Finds the armor piece on an item from the plugin's custom data marker.
     * The base material and the custom data marker must both match; custom
     * model data alone is only visual.
     */
    public Optional<CheeseArmorPiece> identify(ItemStack item) {
        if (item == null) {
            return Optional.empty();
        }
        String stored = item.getPersistentDataContainer().get(ITEM_ARMOR_KEY, PersistentDataType.STRING);
        CheeseArmorPiece piece = CheeseArmorPiece.byId(stored).orElse(null);
        if (piece == null || item.getType() != piece.material()) {
            return Optional.empty();
        }
        return Optional.of(piece);
    }

    /** Returns true when all four stacks are the matching genuine Cheese Armor pieces. */
    public boolean hasFullSet(ItemStack helmet, ItemStack chestplate, ItemStack leggings, ItemStack boots) {
        return identify(helmet).orElse(null) == CheeseArmorPiece.HELMET
            && identify(chestplate).orElse(null) == CheeseArmorPiece.CHESTPLATE
            && identify(leggings).orElse(null) == CheeseArmorPiece.LEGGINGS
            && identify(boots).orElse(null) == CheeseArmorPiece.BOOTS;
    }

    /** Runs periodically: keeps the full set bonus in sync with worn armor. */
    public void tick() {
        for (Player player : Bukkit.getOnlinePlayers()) {
            if (player.isDead()) {
                continue;
            }
            PlayerInventory inventory = player.getInventory();
            update(player, hasFullSet(
                inventory.getHelmet(),
                inventory.getChestplate(),
                inventory.getLeggings(),
                inventory.getBoots()
            ));
        }
    }

    /**
     * Applies or refreshes the full set bonus while {@code fullSet} is true,
     * or removes the effects owned by this plugin when it is false.
     */
    void update(Player player, boolean fullSet) {
        Objects.requireNonNull(player, "player");
        UUID playerId = player.getUniqueId();
        if (!fullSet) {
            removeBonus(player, playerId);
            return;
        }
        Set<PotionEffectType> owned = ownedBonuses.computeIfAbsent(playerId, key -> new HashSet<>());
        ownOrKeep(player, PotionEffectType.RESISTANCE, RESISTANCE_AMPLIFIER, owned);
        ownOrKeep(player, PotionEffectType.FIRE_RESISTANCE, FIRE_RESISTANCE_AMPLIFIER, owned);
        if (owned.isEmpty()) {
            ownedBonuses.remove(playerId);
        }
    }

    /** Called on quit and plugin disable: removes the bonus effects owned by the plugin. */
    public void suspend(Player player) {
        Objects.requireNonNull(player, "player");
        removeBonus(player, player.getUniqueId());
    }

    private void ownOrKeep(Player player, PotionEffectType type, int amplifier, Set<PotionEffectType> owned) {
        PotionEffect existing = player.getPotionEffect(type);
        if (existing != null && isExternalStrongerOrLonger(existing, amplifier)) {
            owned.remove(type);
            return;
        }
        if (existing != null && isOurs(existing, amplifier) && existing.getDuration() > BONUS_RENEW_BELOW_TICKS) {
            // Still ours with plenty of time left: keep it so the HUD timer does not jump.
            owned.add(type);
            return;
        }
        player.removePotionEffect(type);
        if (player.addPotionEffect(new PotionEffect(type, BONUS_DURATION_TICKS, amplifier, false, true, true))) {
            owned.add(type);
        } else {
            owned.remove(type);
        }
    }

    private void removeBonus(Player player, UUID playerId) {
        Set<PotionEffectType> owned = ownedBonuses.remove(playerId);
        if (owned == null || owned.isEmpty()) {
            return;
        }
        for (PotionEffectType type : owned) {
            PotionEffect existing = player.getPotionEffect(type);
            if (existing != null && isOurs(existing, bonusAmplifier(type))) {
                player.removePotionEffect(type);
            }
        }
    }

    private static int bonusAmplifier(PotionEffectType type) {
        return PotionEffectType.RESISTANCE.equals(type) ? RESISTANCE_AMPLIFIER : FIRE_RESISTANCE_AMPLIFIER;
    }

    private static boolean isExternalStrongerOrLonger(PotionEffect effect, int amplifier) {
        if (effect.getAmplifier() > amplifier) {
            return true;
        }
        return effect.getAmplifier() == amplifier
            && effect.getDuration() > BONUS_DURATION_TICKS + BONUS_MATCH_TOLERANCE_TICKS;
    }

    private static boolean isOurs(PotionEffect effect, int amplifier) {
        return effect.getAmplifier() == amplifier
            && !effect.isAmbient()
            && effect.hasParticles()
            && effect.hasIcon()
            && effect.getDuration() <= BONUS_DURATION_TICKS + BONUS_MATCH_TOLERANCE_TICKS;
    }

    private static AttributeModifier modifier(CheeseArmorPiece piece, String suffix, double amount) {
        NamespacedKey key = new NamespacedKey(NAMESPACE, piece.id() + "_" + suffix);
        return new AttributeModifier(key, amount, Operation.ADD_NUMBER, piece.slotGroup());
    }
}
