package com.waltersplayz.tastytreats;

import io.papermc.paper.datacomponent.DataComponentTypes;
import io.papermc.paper.datacomponent.item.Consumable;
import io.papermc.paper.datacomponent.item.CustomModelData;
import io.papermc.paper.datacomponent.item.FoodProperties;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.UUID;
import java.util.function.Function;
import java.util.logging.Logger;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.attribute.AttributeModifier;
import org.bukkit.attribute.AttributeModifier.Operation;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;
import org.bukkit.persistence.PersistentDataContainer;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;

/**
 * Builds the custom food items and manages their timed player effects.
 *
 * <p>Items are cookies with a custom model data string, a custom data marker,
 * a custom name, lore, food values, and a consumable component. Attribute
 * modifiers are transient so they are never baked into player data. The
 * active food and its end time are stored in the player's persistent data,
 * which lets the effect survive a logout or a server restart.</p>
 */
public final class FoodService {

    public static final int MAX_STACK_SIZE = 16;
    public static final int DURATION_SECONDS = 180;
    public static final int DURATION_TICKS = DURATION_SECONDS * 20;
    public static final long DURATION_MILLIS = DURATION_SECONDS * 1000L;

    private static final String NAMESPACE = "tastytreats";
    private static final NamespacedKey ITEM_FOOD_KEY = new NamespacedKey(NAMESPACE, "food");
    private static final NamespacedKey PLAYER_FOOD_KEY = new NamespacedKey(NAMESPACE, "active_food");
    private static final NamespacedKey PLAYER_UNTIL_KEY = new NamespacedKey(NAMESPACE, "active_until");
    private static final NamespacedKey SCALE_MODIFIER_KEY = new NamespacedKey(NAMESPACE, "food_scale");
    private static final NamespacedKey SPEED_MODIFIER_KEY = new NamespacedKey(NAMESPACE, "food_speed");
    private static final NamespacedKey HEALTH_MODIFIER_KEY = new NamespacedKey(NAMESPACE, "food_health");

    private final Logger logger;
    private final Map<UUID, ActiveEffect> activeEffects = new HashMap<>();

    public FoodService(Logger logger) {
        this.logger = Objects.requireNonNull(logger, "logger");
    }

    /**
     * Creates one stack of a custom food. The amount is clamped to the stack
     * limit; use {@link #createItem(FoodType, int)} in a loop to give more.
     */
    public ItemStack createItem(FoodType type, int amount) {
        Objects.requireNonNull(type, "type");
        int stackAmount = Math.max(1, Math.min(amount, MAX_STACK_SIZE));
        ItemStack item = new ItemStack(Material.COOKIE, stackAmount);

        item.setData(
            DataComponentTypes.CUSTOM_MODEL_DATA,
            CustomModelData.customModelData().addString(type.id()).build()
        );
        item.setData(
            DataComponentTypes.FOOD,
            FoodProperties.food()
                .nutrition(type.nutrition())
                .saturation(type.saturation())
                .canAlwaysEat(true)
                .build()
        );
        item.setData(
            DataComponentTypes.CONSUMABLE,
            Consumable.consumable()
                .consumeSeconds(type.consumeSeconds())
                .animation(type.animation())
                .sound(type.soundKey())
                .hasConsumeParticles(type.consumeParticles())
                .build()
        );
        item.editMeta(meta -> {
            meta.customName(type.displayNameComponent());
            meta.lore(type.loreLines());
            meta.setMaxStackSize(MAX_STACK_SIZE);
        });
        item.editPersistentDataContainer(pdc -> pdc.set(ITEM_FOOD_KEY, PersistentDataType.STRING, type.id()));
        return item;
    }

    /**
     * Finds the food type on an item, first from the plugin's custom data
     * marker and then from the custom model data string.
     */
    public Optional<FoodType> identify(ItemStack item) {
        if (item == null || item.getType() != Material.COOKIE) {
            return Optional.empty();
        }
        String stored = item.getPersistentDataContainer().get(ITEM_FOOD_KEY, PersistentDataType.STRING);
        Optional<FoodType> fromData = FoodType.byId(stored);
        if (fromData.isPresent()) {
            return fromData;
        }
        CustomModelData modelData = item.getData(DataComponentTypes.CUSTOM_MODEL_DATA);
        if (modelData != null && !modelData.strings().isEmpty()) {
            return FoodType.byId(modelData.strings().get(0));
        }
        return Optional.empty();
    }

    /**
     * Applies a food's 3-minute effect. A different active food is replaced;
     * the same food refreshes the timer.
     */
    public void apply(Player player, FoodType type) {
        Objects.requireNonNull(player, "player");
        Objects.requireNonNull(type, "type");
        UUID playerId = player.getUniqueId();

        ActiveEffect previous = activeEffects.remove(playerId);
        FoodType previousType = previous != null ? previous.type() : storedFood(player).orElse(null);
        boolean refreshed = previous != null && previous.type() == type;

        removeAllFoodModifiers(player);
        if (previousType == FoodType.GRILLED_CHEESE && type != FoodType.GRILLED_CHEESE) {
            player.removePotionEffect(PotionEffectType.REGENERATION);
        }

        addFoodModifiers(player, type);
        clampHealth(player);
        if (type.regenerates()) {
            applyRegeneration(player, DURATION_TICKS);
        }

        long expiresAt = System.currentTimeMillis() + DURATION_MILLIS;
        activeEffects.put(playerId, new ActiveEffect(type, expiresAt));
        savePlayerData(player, type, expiresAt);

        if (previousType != null && previousType != type) {
            player.sendMessage(Component.text(
                "Your " + previousType.displayName() + " effect was replaced.",
                NamedTextColor.DARK_GRAY
            ));
        }
        String action = refreshed ? " refreshed for " : " active for ";
        player.sendMessage(Component.text(type.displayName(), type.color())
            .append(Component.text(action + formatDuration(DURATION_MILLIS) + "! ", NamedTextColor.GRAY))
            .append(Component.text(type.summary(), NamedTextColor.WHITE)));
    }

    /**
     * Called when a player joins. Restores an effect that has not expired and
     * removes stale data from an effect that ended while the player was away.
     */
    public void restore(Player player) {
        Objects.requireNonNull(player, "player");
        UUID playerId = player.getUniqueId();

        removeAllFoodModifiers(player);
        activeEffects.remove(playerId);

        FoodType type = storedFood(player).orElse(null);
        Long until = player.getPersistentDataContainer().get(PLAYER_UNTIL_KEY, PersistentDataType.LONG);
        if (type == null || until == null) {
            clearPlayerData(player);
            return;
        }

        long remaining = until - System.currentTimeMillis();
        if (remaining <= 0) {
            clearPlayerData(player);
            if (type.regenerates()) {
                player.removePotionEffect(PotionEffectType.REGENERATION);
            }
            player.sendMessage(effectEndedMessage(type));
            return;
        }

        activeEffects.put(playerId, new ActiveEffect(type, until));
        addFoodModifiers(player, type);
        clampHealth(player);
        if (type.regenerates()) {
            int ticks = (int) Math.max(1L, Math.min(Integer.MAX_VALUE, (remaining + 49L) / 50L));
            applyRegeneration(player, ticks);
        }
        player.sendMessage(Component.text(type.displayName(), type.color())
            .append(Component.text(" is still active for " + formatDuration(remaining) + "! ", NamedTextColor.GRAY))
            .append(Component.text(type.summary(), NamedTextColor.WHITE)));
    }

    /**
     * Called on quit and plugin disable. Removes the temporary attribute
     * modifiers but keeps the player's saved timer for the next login.
     */
    public void suspend(Player player) {
        Objects.requireNonNull(player, "player");
        activeEffects.remove(player.getUniqueId());
        removeAllFoodModifiers(player);
        clampHealth(player);
    }

    /** Removes the active effect, its modifiers, and its saved timer. */
    public void clear(Player player, boolean announce) {
        Objects.requireNonNull(player, "player");
        ActiveEffect removed = activeEffects.remove(player.getUniqueId());
        FoodType type = removed != null ? removed.type() : storedFood(player).orElse(null);

        removeAllFoodModifiers(player);
        clearPlayerData(player);
        if (type == FoodType.GRILLED_CHEESE) {
            player.removePotionEffect(PotionEffectType.REGENERATION);
        }
        clampHealth(player);
        if (announce && type != null) {
            player.sendMessage(effectEndedMessage(type));
        }
    }

    /** Runs once per second and ends expired effects for online players. */
    public void tick() {
        tick(System.currentTimeMillis(), Bukkit::getPlayer);
    }

    void tick(long now, Function<UUID, Player> onlineResolver) {
        if (activeEffects.isEmpty()) {
            return;
        }
        Iterator<Map.Entry<UUID, ActiveEffect>> iterator = activeEffects.entrySet().iterator();
        while (iterator.hasNext()) {
            Map.Entry<UUID, ActiveEffect> entry = iterator.next();
            ActiveEffect effect = entry.getValue();
            if (effect.expiresAtMillis() > now) {
                continue;
            }
            iterator.remove();

            Player player = onlineResolver.apply(entry.getKey());
            if (player == null || !player.isOnline()) {
                // The saved timer stays in player data and is handled on the next login.
                continue;
            }
            removeAllFoodModifiers(player);
            clearPlayerData(player);
            if (effect.type().regenerates()) {
                player.removePotionEffect(PotionEffectType.REGENERATION);
            }
            clampHealth(player);
            player.sendMessage(effectEndedMessage(effect.type()));
        }
    }

    public static String formatDuration(long remainingMillis) {
        long totalSeconds = Math.max(0L, (remainingMillis + 999L) / 1000L);
        return String.format(Locale.ROOT, "%d:%02d", totalSeconds / 60L, totalSeconds % 60L);
    }

    private Optional<FoodType> storedFood(Player player) {
        return FoodType.byId(player.getPersistentDataContainer().get(PLAYER_FOOD_KEY, PersistentDataType.STRING));
    }

    private void savePlayerData(Player player, FoodType type, long expiresAt) {
        PersistentDataContainer pdc = player.getPersistentDataContainer();
        pdc.set(PLAYER_FOOD_KEY, PersistentDataType.STRING, type.id());
        pdc.set(PLAYER_UNTIL_KEY, PersistentDataType.LONG, expiresAt);
    }

    private void clearPlayerData(Player player) {
        PersistentDataContainer pdc = player.getPersistentDataContainer();
        pdc.remove(PLAYER_FOOD_KEY);
        pdc.remove(PLAYER_UNTIL_KEY);
    }

    private Component effectEndedMessage(FoodType type) {
        return Component.text("Your ", NamedTextColor.GRAY)
            .append(Component.text(type.displayName(), type.color()))
            .append(Component.text(" effect has ended.", NamedTextColor.GRAY));
    }

    private void applyRegeneration(Player player, int durationTicks) {
        // Replace any existing regeneration so the visible timer matches our food timer.
        player.removePotionEffect(PotionEffectType.REGENERATION);
        player.addPotionEffect(new PotionEffect(PotionEffectType.REGENERATION, durationTicks, 0, false, true, true));
    }

    private void addFoodModifiers(Player player, FoodType type) {
        if (type.scaleBonus() != 0.0) {
            addModifier(player, Attribute.SCALE, SCALE_MODIFIER_KEY, type.scaleBonus(), Operation.ADD_NUMBER);
        }
        if (type.speedMultiplier() != 0.0) {
            addModifier(player, Attribute.MOVEMENT_SPEED, SPEED_MODIFIER_KEY, type.speedMultiplier(), Operation.MULTIPLY_SCALAR_1);
        }
        if (type.healthBonus() != 0.0) {
            addModifier(player, Attribute.MAX_HEALTH, HEALTH_MODIFIER_KEY, type.healthBonus(), Operation.ADD_NUMBER);
        }
    }

    private void addModifier(Player player, Attribute attribute, NamespacedKey key, double amount, Operation operation) {
        AttributeInstance instance = player.getAttribute(attribute);
        if (instance == null) {
            logger.warning("Player " + player.getName() + " has no attribute " + attribute + "; skipping modifier.");
            return;
        }
        instance.removeModifier(key);
        instance.addTransientModifier(new AttributeModifier(key, amount, operation));
    }

    private void removeAllFoodModifiers(Player player) {
        removeModifier(player, Attribute.SCALE, SCALE_MODIFIER_KEY);
        removeModifier(player, Attribute.MOVEMENT_SPEED, SPEED_MODIFIER_KEY);
        removeModifier(player, Attribute.MAX_HEALTH, HEALTH_MODIFIER_KEY);
    }

    private void removeModifier(Player player, Attribute attribute, NamespacedKey key) {
        AttributeInstance instance = player.getAttribute(attribute);
        if (instance != null) {
            instance.removeModifier(key);
        }
    }

    private void clampHealth(Player player) {
        if (player.isDead()) {
            return;
        }
        double currentHealth = player.getHealth();
        if (currentHealth <= 0.0) {
            return;
        }
        AttributeInstance maxHealth = player.getAttribute(Attribute.MAX_HEALTH);
        if (maxHealth == null) {
            return;
        }
        double max = maxHealth.getValue();
        if (currentHealth > max) {
            player.setHealth(Math.max(1.0, max));
        }
    }

    private record ActiveEffect(FoodType type, long expiresAtMillis) {
    }
}
