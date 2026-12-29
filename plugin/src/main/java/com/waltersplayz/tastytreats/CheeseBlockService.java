package com.waltersplayz.tastytreats;

import java.util.Objects;
import java.util.Optional;
import java.util.UUID;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.SoundCategory;
import org.bukkit.World;
import org.bukkit.block.Block;
import org.bukkit.block.BlockFace;
import org.bukkit.entity.Display;
import org.bukkit.entity.Entity;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.ItemDisplay;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.util.BoundingBox;

/**
 * Makes the Block of Cheese a placeable food that is eaten like cake.
 *
 * <p>Without mods a plugin cannot add a new block type, so a placed cheese
 * block is a pair of entities: an {@link ItemDisplay} draws the cheese model
 * (with seven bite stages from the resource pack) and an {@link Interaction}
 * gives it a cake-sized click area. Both carry a custom data marker, so only
 * cheese blocks made by this plugin can be eaten or broken. The {@link Block}
 * cell itself stays air, which keeps the cheese from blocking movement or
 * building; {@link CheeseBlockListener} removes it when a block is placed in
 * the same cell or its support disappears.</p>
 *
 * <p>Each right-click takes one of the seven slices, restores hunger, and
 * applies the 3-minute Block of Cheese effect. The last slice removes the
 * entities. Breaking a full, untouched block returns the Block of Cheese item;
 * a partly eaten block drops nothing, like a partly eaten cake.</p>
 */
public final class CheeseBlockService {

    /** Number of slices in one placed Block of Cheese. */
    public static final int SLICES = 7;
    public static final float HITBOX_WIDTH = 0.875F;
    public static final float HITBOX_HEIGHT = 0.5F;
    public static final String MODEL_NAMESPACE = "foodpack";
    public static final String MODEL_PREFIX = "cheese/bites_";

    private static final String NAMESPACE = "tastytreats";
    private static final String MARKER_VALUE = FoodType.BLOCK_OF_CHEESE.id();
    private static final NamespacedKey CHEESE_MARKER = new NamespacedKey(NAMESPACE, "cheese_block");
    private static final NamespacedKey DISPLAY_KEY = new NamespacedKey(NAMESPACE, "cheese_display");
    private static final NamespacedKey BITES_KEY = new NamespacedKey(NAMESPACE, "cheese_bites");

    private final FoodService foodService;

    public CheeseBlockService(FoodService foodService) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
    }

    /** The item model key for a bite stage, from 0 (full block) to 6 (one slice left). */
    public static NamespacedKey modelForBites(int bites) {
        if (bites < 0 || bites >= SLICES) {
            throw new IllegalArgumentException("bites must be from 0 to " + (SLICES - 1) + ": " + bites);
        }
        return Objects.requireNonNull(
            NamespacedKey.fromString(MODEL_NAMESPACE + ":" + MODEL_PREFIX + bites),
            "item model for cheese bite stage " + bites
        );
    }

    /** The paper item that the display entity renders with the placed cheese model. */
    public static ItemStack displayItem(int bites) {
        ItemStack item = new ItemStack(Material.PAPER);
        NamespacedKey model = modelForBites(bites);
        item.editMeta(meta -> meta.setItemModel(model));
        return item;
    }

    /** True when the entity is a live cheese interaction spawned by this service. */
    public boolean isCheese(Entity entity) {
        return entity instanceof Interaction interaction
            && interaction.isValid()
            && isMarked(interaction);
    }

    /** True when a cheese block can be placed in this cell: air above a solid block, with no cheese already there. */
    public boolean canPlaceAt(Block target) {
        if (target == null || !target.getType().isAir()) {
            return false;
        }
        World world = target.getWorld();
        if (target.getY() < world.getMinHeight() || target.getY() >= world.getMaxHeight()) {
            return false;
        }
        if (!target.getRelative(BlockFace.DOWN).getType().isSolid()) {
            return false;
        }
        return findCheeseAt(target).isEmpty();
    }

    /**
     * Places a cheese block in an empty cell. The cell must be air above a
     * solid block. Returns the clickable interaction entity, or {@code null}
     * when the cell cannot hold a cheese block.
     */
    public Interaction place(Block target) {
        if (!canPlaceAt(target)) {
            return null;
        }
        Location hitboxLocation = target.getLocation().add(0.5, 0.0, 0.5);
        World world = hitboxLocation.getWorld();
        Interaction interaction = world.spawn(hitboxLocation, Interaction.class);
        interaction.setInteractionWidth(HITBOX_WIDTH);
        interaction.setInteractionHeight(HITBOX_HEIGHT);
        interaction.setResponsive(true);
        interaction.setPersistent(true);
        interaction.setGravity(false);
        interaction.setSilent(true);
        interaction.getPersistentDataContainer().set(CHEESE_MARKER, PersistentDataType.STRING, MARKER_VALUE);
        interaction.getPersistentDataContainer().set(BITES_KEY, PersistentDataType.INTEGER, 0);

        ItemDisplay display = spawnDisplay(hitboxLocation.clone().add(0.0, 0.5, 0.0), 0);
        interaction.getPersistentDataContainer().set(DISPLAY_KEY, PersistentDataType.STRING, display.getUniqueId().toString());
        return interaction;
    }

    /** The number of slices already eaten, from 0 to 6. */
    public int bites(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        Integer stored = interaction.getPersistentDataContainer().get(BITES_KEY, PersistentDataType.INTEGER);
        if (stored == null) {
            return 0;
        }
        return Math.max(0, Math.min(stored, SLICES - 1));
    }

    /** The display entity that draws a cheese block, if it is still loaded. */
    public Optional<ItemDisplay> displayOf(Interaction interaction) {
        if (interaction == null) {
            return Optional.empty();
        }
        String stored = interaction.getPersistentDataContainer().get(DISPLAY_KEY, PersistentDataType.STRING);
        if (stored == null) {
            return Optional.empty();
        }
        UUID id;
        try {
            id = UUID.fromString(stored);
        } catch (IllegalArgumentException exception) {
            return Optional.empty();
        }
        Entity entity = Bukkit.getEntity(id);
        if (entity instanceof ItemDisplay display && display.isValid() && isMarked(display)) {
            return Optional.of(display);
        }
        return Optional.empty();
    }

    /** Finds the cheese block in a cell, when one is there. */
    public Optional<Interaction> findCheeseAt(Block block) {
        if (block == null) {
            return Optional.empty();
        }
        BoundingBox cell = new BoundingBox(
            block.getX(), block.getY(), block.getZ(),
            block.getX() + 1.0, block.getY() + 1.0, block.getZ() + 1.0
        );
        for (Entity entity : block.getWorld().getNearbyEntities(cell)) {
            if (isCheese(entity)) {
                return Optional.of((Interaction) entity);
            }
        }
        return Optional.empty();
    }

    /**
     * Eats one slice: takes the bite, restores hunger, applies the Block of
     * Cheese effect, and shows how many slices remain. Slices can be eaten even
     * when the player is full, like every other Tasty Treats food.
     */
    public boolean eat(Player player, Interaction interaction) {
        Objects.requireNonNull(player, "player");
        Objects.requireNonNull(interaction, "interaction");
        if (!isCheese(interaction)) {
            return false;
        }
        int remaining = bite(interaction);
        feed(player);
        foodService.apply(player, FoodType.BLOCK_OF_CHEESE);
        player.sendActionBar(actionBar(remaining));
        return true;
    }

    /**
     * Takes one bite from a cheese block. The display advances to the next
     * bite stage, and the last bite removes both entities. Returns the number
     * of slices left, where 0 means the block is gone.
     */
    public int bite(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        if (!isCheese(interaction)) {
            return 0;
        }
        int next = bites(interaction) + 1;
        Location center = interaction.getLocation().add(0.0, 0.3, 0.0);
        if (next >= SLICES) {
            remove(interaction);
            playBiteEffects(center, true);
            return 0;
        }
        interaction.getPersistentDataContainer().set(BITES_KEY, PersistentDataType.INTEGER, next);
        updateDisplay(interaction, next);
        playBiteEffects(center, false);
        return SLICES - next;
    }

    /**
     * Breaks a cheese block at a cell, if one is there. Returns true when a
     * block was removed.
     */
    public boolean breakAt(Block block, boolean dropIfWhole) {
        Optional<Interaction> cheese = findCheeseAt(block);
        if (cheese.isEmpty()) {
            return false;
        }
        breakCheese(cheese.get(), dropIfWhole);
        return true;
    }

    /**
     * Breaks a cheese block. When {@code dropIfWhole} is true and no slice has
     * been eaten, the Block of Cheese item drops on the ground.
     */
    public void breakCheese(Interaction interaction, boolean dropIfWhole) {
        Objects.requireNonNull(interaction, "interaction");
        if (!isCheese(interaction)) {
            return;
        }
        int eaten = bites(interaction);
        Location base = interaction.getLocation().clone();
        World world = base.getWorld();
        remove(interaction);
        Location center = base.clone().add(0.0, 0.3, 0.0);
        playBreakEffects(center);
        if (dropIfWhole && eaten == 0) {
            world.dropItemNaturally(base.clone().add(0.0, 0.5, 0.0), foodService.createItem(FoodType.BLOCK_OF_CHEESE, 1));
        }
    }

    private void feed(Player player) {
        FoodType cheese = FoodType.BLOCK_OF_CHEESE;
        int food = Math.min(20, player.getFoodLevel() + cheese.nutrition());
        player.setFoodLevel(food);
        float saturation = Math.min(player.getSaturation() + cheese.saturation(), (float) food);
        player.setSaturation(Math.max(0.0F, saturation));
        player.sendHealthUpdate();
    }

    private ItemDisplay spawnDisplay(Location center, int bites) {
        ItemDisplay display = center.getWorld().spawn(center, ItemDisplay.class);
        display.setPersistent(true);
        display.setGravity(false);
        display.setSilent(true);
        display.setBillboard(Display.Billboard.FIXED);
        display.setItemDisplayTransform(ItemDisplay.ItemDisplayTransform.NONE);
        display.setItemStack(displayItem(bites));
        display.getPersistentDataContainer().set(CHEESE_MARKER, PersistentDataType.STRING, MARKER_VALUE);
        return display;
    }

    private void updateDisplay(Interaction interaction, int bites) {
        ItemDisplay display = displayOf(interaction).orElse(null);
        if (display == null) {
            // The display was removed by something else; bring it back at the current bite stage.
            Location center = interaction.getLocation().clone().add(0.0, 0.5, 0.0);
            display = spawnDisplay(center, bites);
            interaction.getPersistentDataContainer().set(DISPLAY_KEY, PersistentDataType.STRING, display.getUniqueId().toString());
        } else {
            display.setItemStack(displayItem(bites));
        }
    }

    private void remove(Interaction interaction) {
        displayOf(interaction).ifPresent(Entity::remove);
        if (interaction.isValid()) {
            interaction.remove();
        }
    }

    private void playBiteEffects(Location center, boolean lastSlice) {
        World world = center.getWorld();
        world.playSound(center, Sound.ENTITY_GENERIC_EAT, SoundCategory.PLAYERS, 0.9F, lastSlice ? 0.9F : 1.0F);
        int crumbs = lastSlice ? 16 : 8;
        world.spawnParticle(Particle.BLOCK_CRUMBLE, center, crumbs, 0.22, 0.08, 0.22, 0.0, Material.SPONGE.createBlockData());
    }

    private void playBreakEffects(Location center) {
        World world = center.getWorld();
        world.playSound(center, Sound.BLOCK_SLIME_BLOCK_BREAK, SoundCategory.BLOCKS, 0.8F, 1.3F);
        world.spawnParticle(Particle.BLOCK_CRUMBLE, center, 22, 0.28, 0.16, 0.28, 0.0, Material.SPONGE.createBlockData());
    }

    private Component actionBar(int remaining) {
        Component name = Component.text("Block of Cheese", FoodType.BLOCK_OF_CHEESE.color());
        if (remaining <= 0) {
            return name.append(Component.text(" eaten!", NamedTextColor.GRAY));
        }
        return name.append(Component.text(": " + remaining + (remaining == 1 ? " slice left" : " slices left"), NamedTextColor.GRAY));
    }

    private static boolean isMarked(Entity entity) {
        return entity != null
            && MARKER_VALUE.equals(entity.getPersistentDataContainer().get(CHEESE_MARKER, PersistentDataType.STRING));
    }
}
