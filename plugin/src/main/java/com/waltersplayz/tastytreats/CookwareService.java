package com.waltersplayz.tastytreats;

import java.util.Objects;
import java.util.Optional;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.inventory.ItemStack;
import org.bukkit.persistence.PersistentDataType;

/**
 * Builds the Oven and Frying Pan items and recognises them from their custom
 * data marker. The resource pack draws them through the {@code item_model}
 * component ({@code foodpack:cook/oven} and {@code foodpack:cook/pan}), so the
 * base item is paper and nothing about them depends on custom model data.
 */
public final class CookwareService {

    public static final int MAX_STACK_SIZE = 16;
    public static final String NAMESPACE = "tastytreats";

    private static final NamespacedKey ITEM_COOKWARE_KEY = new NamespacedKey(NAMESPACE, "cookware");

    /** Creates one stack of an Oven or Frying Pan. The amount is clamped to the stack limit. */
    public ItemStack createItem(CookwareType type, int amount) {
        Objects.requireNonNull(type, "type");
        int stackAmount = Math.max(1, Math.min(amount, MAX_STACK_SIZE));
        ItemStack item = new ItemStack(Material.PAPER, stackAmount);
        item.editMeta(meta -> {
            meta.setItemModel(type.itemModelKey());
            meta.customName(type.displayNameComponent());
            meta.lore(type.loreLines());
            meta.setMaxStackSize(MAX_STACK_SIZE);
        });
        item.editPersistentDataContainer(pdc -> pdc.set(ITEM_COOKWARE_KEY, PersistentDataType.STRING, type.id()));
        return item;
    }

    /**
     * Finds the cookware type on an item from the plugin's custom data marker.
     * The base material and the marker must both match; the model alone is only visual.
     */
    public Optional<CookwareType> identify(ItemStack item) {
        if (item == null || item.getType() != Material.PAPER) {
            return Optional.empty();
        }
        String stored = item.getPersistentDataContainer().get(ITEM_COOKWARE_KEY, PersistentDataType.STRING);
        return CookwareType.byId(stored);
    }
}
