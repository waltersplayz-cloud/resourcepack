package com.waltersplayz.tastytreats;

import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ThreadLocalRandom;
import java.util.logging.Logger;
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
import org.bukkit.persistence.PersistentDataContainer;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.util.BoundingBox;

/**
 * Runs the placed Oven and the Frying Pan that sits on top of it.
 *
 * <p>Without mods a plugin cannot add a new block type, so a placed oven is a
 * pair of entities: an {@link ItemDisplay} draws the 3D oven model from the
 * resource pack and an {@link Interaction} gives it a click area. The pan is a
 * second {@link ItemDisplay} on the oven's cooktop. All entities carry the
 * {@code tastytreats:oven} marker, so only ovens made by this plugin work.</p>
 *
 * <p>The interaction's persistent data is the single source of truth for the
 * station: the pan flag, the four ingredient slots (item bytes), the active
 * recipe and its start and end times. That keeps the station alive across a
 * chunk unload or a server restart. Cooking is time based: when the end time
 * has passed, the next tick or interaction marks the dish as done and the
 * result can be taken from the menu.</p>
 */
public final class OvenService {

    public static final String OVEN_MARKER_VALUE = "oven";
    public static final float HITBOX_WIDTH = 0.9F;
    public static final float HITBOX_HEIGHT = 1.0F;
    /** The pan display stands this far above the oven base so the pan rests on the full-block cooktop. */
    public static final float PAN_DISPLAY_OFFSET = 1.5F;
    /** The cooktop surface, in blocks above the oven base (16 px of the 16 px model). */
    public static final double COOKTOP_HEIGHT = 1.0D;
    public static final String OVEN_MODEL = "foodpack:cook/oven";
    public static final String PAN_MODEL = "foodpack:cook/pan";
    public static final int INGREDIENT_SLOTS = 4;

    private static final String NAMESPACE = "tastytreats";
    private static final NamespacedKey MARKER_KEY = new NamespacedKey(NAMESPACE, "oven");
    private static final NamespacedKey DISPLAY_KEY = new NamespacedKey(NAMESPACE, "oven_display");
    private static final NamespacedKey PAN_KEY = new NamespacedKey(NAMESPACE, "oven_pan");
    private static final NamespacedKey YAW_KEY = new NamespacedKey(NAMESPACE, "oven_yaw");
    private static final NamespacedKey RECIPE_KEY = new NamespacedKey(NAMESPACE, "oven_recipe");
    private static final NamespacedKey DONE_KEY = new NamespacedKey(NAMESPACE, "oven_done");
    private static final NamespacedKey START_KEY = new NamespacedKey(NAMESPACE, "oven_start");
    private static final NamespacedKey END_KEY = new NamespacedKey(NAMESPACE, "oven_end");
    private static final NamespacedKey[] INGREDIENT_KEYS = {
        new NamespacedKey(NAMESPACE, "oven_in0"),
        new NamespacedKey(NAMESPACE, "oven_in1"),
        new NamespacedKey(NAMESPACE, "oven_in2"),
        new NamespacedKey(NAMESPACE, "oven_in3"),
    };

    /** What the station is doing right now. */
    public enum State {
        IDLE,
        COOKING,
        DONE
    }

    private final FoodService foodService;
    private final CheeseBlockService cheeseBlocks;
    private final CookwareService cookwareService;
    private final Logger logger;
    private final Set<UUID> activeCooks = new LinkedHashSet<>();

    public OvenService(FoodService foodService, CheeseBlockService cheeseBlocks, CookwareService cookwareService, Logger logger) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.cheeseBlocks = Objects.requireNonNull(cheeseBlocks, "cheeseBlocks");
        this.cookwareService = Objects.requireNonNull(cookwareService, "cookwareService");
        this.logger = Objects.requireNonNull(logger, "logger");
    }

    // ------------------------------------------------------------------
    // Model keys and display items
    // ------------------------------------------------------------------

    public static NamespacedKey ovenModelKey() {
        return Objects.requireNonNull(NamespacedKey.fromString(OVEN_MODEL), OVEN_MODEL);
    }

    public static NamespacedKey panModelKey() {
        return Objects.requireNonNull(NamespacedKey.fromString(PAN_MODEL), PAN_MODEL);
    }

    /** The paper item an ItemDisplay renders with the given model id. */
    public static ItemStack displayItem(NamespacedKey model) {
        Objects.requireNonNull(model, "model");
        ItemStack item = new ItemStack(Material.PAPER);
        item.editMeta(meta -> meta.setItemModel(model));
        return item;
    }

    /** Snaps a yaw to the nearest 90 degrees in the range 0 to 270. */
    public static float snapYaw(float yaw) {
        float wrapped = ((yaw % 360.0F) + 360.0F) % 360.0F;
        float snapped = Math.round(wrapped / 90.0F) * 90.0F;
        return snapped >= 360.0F ? snapped - 360.0F : snapped;
    }

    /**
     * The display yaw that turns the oven front toward the player who placed it.
     * An ItemDisplay shows the model front in the direction of its own yaw, so
     * the oven faces the opposite of the player's facing direction.
     */
    public static float facingYaw(float playerYaw) {
        return snapYaw(playerYaw + 180.0F);
    }

    /** True when the entity is a live oven interaction spawned by this service. */
    public boolean isOven(Entity entity) {
        return entity instanceof Interaction interaction && interaction.isValid() && isMarked(interaction);
    }

    /** True when the entity is an oven display or pan display spawned by this service. */
    public boolean isOvenPart(Entity entity) {
        return entity instanceof ItemDisplay display && display.isValid() && isMarked(display);
    }

    // ------------------------------------------------------------------
    // Placing, finding, and breaking
    // ------------------------------------------------------------------

    /**
     * True when an oven can be placed in this cell: an air cell above a solid
     * block, with an air cell above it for the pan, and no cheese or oven
     * already there.
     */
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
        if (!target.getRelative(BlockFace.UP).getType().isAir()) {
            return false;
        }
        if (cheeseBlocks.findCheeseAt(target).isPresent()) {
            return false;
        }
        return findOvenAt(target).isEmpty();
    }

    /**
     * Places an oven in an empty cell above a solid block, with the oven front
     * turned to {@code yaw}. Returns the clickable interaction, or {@code null}
     * when the cell cannot hold an oven.
     */
    public Interaction place(Block target, float yaw) {
        if (!canPlaceAt(target)) {
            return null;
        }
        float snapped = snapYaw(yaw);
        Location base = target.getLocation().add(0.5, 0.0, 0.5);
        World world = base.getWorld();
        Interaction interaction = world.spawn(base, Interaction.class);
        interaction.setInteractionWidth(HITBOX_WIDTH);
        interaction.setInteractionHeight(HITBOX_HEIGHT);
        interaction.setResponsive(true);
        interaction.setPersistent(true);
        interaction.setGravity(false);
        interaction.setSilent(true);
        interaction.getPersistentDataContainer().set(MARKER_KEY, PersistentDataType.STRING, OVEN_MARKER_VALUE);
        interaction.getPersistentDataContainer().set(YAW_KEY, PersistentDataType.FLOAT, snapped);

        ItemDisplay display = spawnOvenDisplay(base, snapped);
        interaction.getPersistentDataContainer().set(DISPLAY_KEY, PersistentDataType.STRING, display.getUniqueId().toString());
        return interaction;
    }

    /** Finds the oven in a cell, when one is there. */
    public Optional<Interaction> findOvenAt(Block block) {
        if (block == null) {
            return Optional.empty();
        }
        BoundingBox cell = new BoundingBox(
            block.getX(), block.getY(), block.getZ(),
            block.getX() + 1.0, block.getY() + 1.0, block.getZ() + 1.0
        );
        for (Entity entity : block.getWorld().getNearbyEntities(cell)) {
            if (isOven(entity)) {
                return Optional.of((Interaction) entity);
            }
        }
        return Optional.empty();
    }

    /**
     * Breaks an oven at a cell, if one is there. Returns true when an oven was removed.
     */
    public boolean breakAt(Block block, boolean dropItems) {
        Optional<Interaction> oven = findOvenAt(block);
        if (oven.isEmpty()) {
            return false;
        }
        breakOven(oven.get(), dropItems);
        return true;
    }

    /**
     * Breaks an oven: removes the oven and pan displays and the interaction.
     * When {@code dropItems} is true it drops the Oven item, the Frying Pan
     * when one is on the oven, the items in the ingredient slots and a finished
     * dish waiting in the result slot.
     */
    public void breakOven(Interaction interaction, boolean dropItems) {
        Objects.requireNonNull(interaction, "interaction");
        if (!isOven(interaction)) {
            return;
        }
        boolean hadPan = hasPan(interaction);
        List<ItemStack> slots = ingredients(interaction);
        OvenRecipe recipe = recipeOf(interaction).orElse(null);
        boolean dishReady = recipe != null && state(interaction) == State.DONE;
        Location base = interaction.getLocation().clone();
        World world = base.getWorld();

        removePanDisplay(interaction);
        ovenDisplayOf(interaction).ifPresent(Entity::remove);
        if (interaction.isValid()) {
            interaction.remove();
        }
        activeCooks.remove(interaction.getUniqueId());

        Location center = base.clone().add(0.0, 0.5, 0.0);
        world.playSound(center, Sound.BLOCK_METAL_BREAK, SoundCategory.BLOCKS, 0.9F, 0.85F);
        world.spawnParticle(Particle.SMOKE, center, 8, 0.25, 0.25, 0.25, 0.01);
        if (!dropItems) {
            return;
        }
        world.dropItemNaturally(center, cookwareService.createItem(CookwareType.OVEN, 1));
        if (hadPan) {
            world.dropItemNaturally(center, cookwareService.createItem(CookwareType.PAN, 1));
        }
        for (ItemStack stack : slots) {
            if (stack != null && !stack.getType().isAir() && stack.getAmount() > 0) {
                world.dropItemNaturally(center, stack);
            }
        }
        if (dishReady) {
            world.dropItemNaturally(center, foodService.createItem(recipe.dish(), 1));
        }
    }

    // ------------------------------------------------------------------
    // Displays and the pan
    // ------------------------------------------------------------------

    /** Re-creates the oven display or the pan display when something removed them. */
    public void ensureDisplays(Interaction interaction) {
        if (!isOven(interaction)) {
            return;
        }
        Location base = interaction.getLocation();
        float yaw = yawOf(interaction);
        if (ovenDisplayOf(interaction).isEmpty()) {
            ItemDisplay display = spawnOvenDisplay(base, yaw);
            interaction.getPersistentDataContainer().set(DISPLAY_KEY, PersistentDataType.STRING, display.getUniqueId().toString());
        }
        if (hasPan(interaction) && panDisplayOf(interaction).isEmpty()) {
            ItemDisplay pan = spawnPanDisplay(base, yaw);
            interaction.getPersistentDataContainer().set(PAN_KEY, PersistentDataType.STRING, pan.getUniqueId().toString());
        }
    }

    /** The oven display entity, if it is still loaded. */
    public Optional<ItemDisplay> ovenDisplayOf(Interaction interaction) {
        return displayByKey(interaction, DISPLAY_KEY);
    }

    /** The pan display entity, if a pan is on the oven and its display is still loaded. */
    public Optional<ItemDisplay> panDisplayOf(Interaction interaction) {
        return displayByKey(interaction, PAN_KEY);
    }

    /** True when a Frying Pan sits on the oven. */
    public boolean hasPan(Interaction interaction) {
        return interaction != null
            && interaction.getPersistentDataContainer().get(PAN_KEY, PersistentDataType.STRING) != null;
    }

    /** The yaw stored when the oven was placed. */
    public float yawOf(Interaction interaction) {
        Float stored = interaction.getPersistentDataContainer().get(YAW_KEY, PersistentDataType.FLOAT);
        return stored == null ? 0.0F : stored;
    }

    /**
     * Sets a Frying Pan on the oven. Returns false when the entity is not an
     * oven or a pan is already there.
     */
    public boolean attachPan(Interaction interaction) {
        if (!isOven(interaction) || hasPan(interaction)) {
            return false;
        }
        ItemDisplay pan = spawnPanDisplay(interaction.getLocation(), yawOf(interaction));
        interaction.getPersistentDataContainer().set(PAN_KEY, PersistentDataType.STRING, pan.getUniqueId().toString());
        return true;
    }

    /** Removes the pan display and clears the pan flag. Returns false when no pan was on the oven. */
    public boolean detachPan(Interaction interaction) {
        if (!isOven(interaction) || !hasPan(interaction)) {
            return false;
        }
        removePanDisplay(interaction);
        return true;
    }

    private void removePanDisplay(Interaction interaction) {
        panDisplayOf(interaction).ifPresent(Entity::remove);
        interaction.getPersistentDataContainer().remove(PAN_KEY);
    }

    private Optional<ItemDisplay> displayByKey(Interaction interaction, NamespacedKey key) {
        if (interaction == null) {
            return Optional.empty();
        }
        String stored = interaction.getPersistentDataContainer().get(key, PersistentDataType.STRING);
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
        if (entity instanceof ItemDisplay display && isOvenPart(display)) {
            return Optional.of(display);
        }
        return Optional.empty();
    }

    private ItemDisplay spawnOvenDisplay(Location base, float yaw) {
        Location center = base.clone().add(0.0, 0.5, 0.0);
        return spawnDisplay(center, ovenModelKey(), yaw);
    }

    private ItemDisplay spawnPanDisplay(Location base, float yaw) {
        Location center = base.clone().add(0.0, PAN_DISPLAY_OFFSET, 0.0);
        return spawnDisplay(center, panModelKey(), yaw);
    }

    private ItemDisplay spawnDisplay(Location center, NamespacedKey model, float yaw) {
        ItemDisplay display = center.getWorld().spawn(center, ItemDisplay.class);
        display.setPersistent(true);
        display.setGravity(false);
        display.setSilent(true);
        display.setBillboard(Display.Billboard.FIXED);
        display.setItemDisplayTransform(ItemDisplay.ItemDisplayTransform.NONE);
        display.setItemStack(displayItem(model));
        display.setRotation(yaw, 0.0F);
        // Display width and height stay at 0, so the client never culls these custom models.
        display.getPersistentDataContainer().set(MARKER_KEY, PersistentDataType.STRING, OVEN_MARKER_VALUE);
        return display;
    }

    // ------------------------------------------------------------------
    // Station state
    // ------------------------------------------------------------------

    /** The current state: idle, cooking, or done with a dish waiting in the result slot. */
    public State state(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        String recipeId = pdc.get(RECIPE_KEY, PersistentDataType.STRING);
        if (recipeId == null) {
            return State.IDLE;
        }
        Byte done = pdc.get(DONE_KEY, PersistentDataType.BYTE);
        if (done != null && done == 1) {
            return State.DONE;
        }
        Long end = pdc.get(END_KEY, PersistentDataType.LONG);
        if (end != null && System.currentTimeMillis() >= end) {
            return State.DONE;
        }
        return State.COOKING;
    }

    /** The recipe being cooked or waiting in the result slot, if any. */
    public Optional<OvenRecipe> recipeOf(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        return OvenRecipe.byId(interaction.getPersistentDataContainer().get(RECIPE_KEY, PersistentDataType.STRING));
    }

    /** Milliseconds left until the dish is done; 0 when idle or already done. */
    public long remainingMillis(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        if (state(interaction) != State.COOKING) {
            return 0L;
        }
        Long end = interaction.getPersistentDataContainer().get(END_KEY, PersistentDataType.LONG);
        return end == null ? 0L : Math.max(0L, end - System.currentTimeMillis());
    }

    /** Progress from 0 to 100 for the dish being cooked. */
    public int progressPercent(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        State state = state(interaction);
        if (state == State.IDLE) {
            return 0;
        }
        if (state == State.DONE) {
            return 100;
        }
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        Long start = pdc.get(START_KEY, PersistentDataType.LONG);
        Long end = pdc.get(END_KEY, PersistentDataType.LONG);
        if (start == null || end == null || end <= start) {
            return 0;
        }
        long elapsed = System.currentTimeMillis() - start;
        long total = end - start;
        return (int) Math.max(0L, Math.min(100L, elapsed * 100L / total));
    }

    /** The four ingredient slots; empty slots are air stacks. */
    public List<ItemStack> ingredients(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        List<ItemStack> slots = new ArrayList<>(INGREDIENT_SLOTS);
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        for (NamespacedKey key : INGREDIENT_KEYS) {
            ItemStack stack = decode(pdc.get(key, PersistentDataType.BYTE_ARRAY));
            slots.add(stack == null ? new ItemStack(Material.AIR) : stack);
        }
        return slots;
    }

    /** Writes one ingredient slot; a null or air stack clears the slot. */
    public void setIngredient(Interaction interaction, int slot, ItemStack stack) {
        Objects.requireNonNull(interaction, "interaction");
        if (slot < 0 || slot >= INGREDIENT_SLOTS) {
            throw new IllegalArgumentException("ingredient slot must be 0 to " + (INGREDIENT_SLOTS - 1) + ": " + slot);
        }
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        if (stack == null || stack.getType().isAir() || stack.getAmount() <= 0) {
            pdc.remove(INGREDIENT_KEYS[slot]);
        } else {
            pdc.set(INGREDIENT_KEYS[slot], PersistentDataType.BYTE_ARRAY, stack.serializeAsBytes());
        }
    }

    /** Replaces all four ingredient slots. */
    public void setIngredients(Interaction interaction, List<ItemStack> slots) {
        Objects.requireNonNull(slots, "slots");
        for (int i = 0; i < INGREDIENT_SLOTS; i++) {
            setIngredient(interaction, i, i < slots.size() ? slots.get(i) : null);
        }
    }

    /** Clears all four ingredient slots. */
    public void clearIngredients(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        for (NamespacedKey key : INGREDIENT_KEYS) {
            pdc.remove(key);
        }
    }

    /** The recipe made by the items in the ingredient slots, if they match one exactly. */
    public Optional<OvenRecipe> matchingRecipe(Interaction interaction) {
        return OvenRecipe.match(ingredients(interaction), foodService);
    }

    /** True when something is in the oven: ingredients, a cooking dish, or a finished dish. */
    public boolean isBusy(Interaction interaction) {
        Objects.requireNonNull(interaction, "interaction");
        if (interaction.getPersistentDataContainer().get(RECIPE_KEY, PersistentDataType.STRING) != null) {
            return true;
        }
        for (ItemStack stack : ingredients(interaction)) {
            if (!stack.getType().isAir()) {
                return true;
            }
        }
        return false;
    }

    /**
     * Marks a cooking dish as done when its end time has passed: stores the
     * done flag, rings the oven bell, puffs smoke over the pan and tells
     * nearby players. Returns true when it finished on this call.
     */
    public boolean finishIfDue(Interaction interaction) {
        if (!isOven(interaction)) {
            return false;
        }
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        String recipeId = pdc.get(RECIPE_KEY, PersistentDataType.STRING);
        if (recipeId == null) {
            return false;
        }
        Byte done = pdc.get(DONE_KEY, PersistentDataType.BYTE);
        if (done != null && done == 1) {
            return false;
        }
        Long end = pdc.get(END_KEY, PersistentDataType.LONG);
        if (end == null || System.currentTimeMillis() < end) {
            return false;
        }
        pdc.set(DONE_KEY, PersistentDataType.BYTE, (byte) 1);
        activeCooks.remove(interaction.getUniqueId());
        OvenRecipe recipe = OvenRecipe.byId(recipeId).orElse(null);
        Location center = interaction.getLocation().clone().add(0.0, 1.05, 0.0);
        World world = center.getWorld();
        world.playSound(center, Sound.BLOCK_BELL_USE, SoundCategory.BLOCKS, 1.0F, 1.35F);
        world.spawnParticle(Particle.CAMPFIRE_COSY_SMOKE, center, 6, 0.18, 0.05, 0.18, 0.01);
        if (recipe != null) {
            Component message = Component.text(recipe.dish().displayName(), recipe.dish().color())
                .append(Component.text(" is ready in the oven!", NamedTextColor.GRAY));
            for (Player player : world.getPlayers()) {
                if (!player.isDead() && player.getLocation().distanceSquared(center) <= 25.0) {
                    player.sendActionBar(message);
                }
            }
        }
        return true;
    }

    /**
     * Brings the station up to date: re-creates missing displays, finishes a
     * dish that became due, and tracks an active cook for particles and the
     * ready bell.
     */
    public void sync(Interaction interaction) {
        if (!isOven(interaction)) {
            return;
        }
        ensureDisplays(interaction);
        if (finishIfDue(interaction)) {
            return;
        }
        if (state(interaction) == State.COOKING) {
            activeCooks.add(interaction.getUniqueId());
        }
    }

    /**
     * Starts cooking the recipe made by the ingredient slots. The ingredients
     * are used up and the dish is done after the recipe's cooking time.
     * Returns false when the oven is not idle, has no pan, or the ingredients
     * do not match a recipe.
     */
    public boolean startCooking(Interaction interaction) {
        if (!isOven(interaction) || !hasPan(interaction)) {
            return false;
        }
        if (finishIfDue(interaction)) {
            return false;
        }
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        if (pdc.get(RECIPE_KEY, PersistentDataType.STRING) != null) {
            return false;
        }
        OvenRecipe recipe = matchingRecipe(interaction).orElse(null);
        if (recipe == null) {
            return false;
        }
        long now = System.currentTimeMillis();
        clearIngredients(interaction);
        pdc.set(RECIPE_KEY, PersistentDataType.STRING, recipe.id());
        pdc.set(DONE_KEY, PersistentDataType.BYTE, (byte) 0);
        pdc.set(START_KEY, PersistentDataType.LONG, now);
        pdc.set(END_KEY, PersistentDataType.LONG, now + recipe.cookMillis());
        activeCooks.add(interaction.getUniqueId());
        Location center = interaction.getLocation().clone().add(0.0, 1.05, 0.0);
        World world = center.getWorld();
        world.playSound(center, Sound.BLOCK_FURNACE_FIRE_CRACKLE, SoundCategory.BLOCKS, 0.8F, 1.25F);
        world.playSound(center, Sound.BLOCK_CAMPFIRE_CRACKLE, SoundCategory.BLOCKS, 0.5F, 1.3F);
        world.spawnParticle(Particle.FLAME, center, 6, 0.2, 0.03, 0.2, 0.005);
        return true;
    }

    /**
     * Takes the finished dish out of the result slot. Returns the dish item and
     * returns the station to idle, or returns an empty stack when nothing is ready.
     */
    public ItemStack takeResult(Interaction interaction) {
        if (!isOven(interaction) || state(interaction) != State.DONE) {
            return new ItemStack(Material.AIR);
        }
        OvenRecipe recipe = recipeOf(interaction).orElse(null);
        if (recipe == null) {
            return new ItemStack(Material.AIR);
        }
        PersistentDataContainer pdc = interaction.getPersistentDataContainer();
        pdc.remove(RECIPE_KEY);
        pdc.remove(DONE_KEY);
        pdc.remove(START_KEY);
        pdc.remove(END_KEY);
        activeCooks.remove(interaction.getUniqueId());
        return foodService.createItem(recipe.dish(), 1);
    }

    /**
     * Runs periodically (every 10 ticks): finishes due dishes, adds cooking
     * particles and a soft sizzle over active ovens. Ovens in unloaded chunks
     * stay tracked and are checked again when their chunk is back.
     */
    public void tick() {
        if (activeCooks.isEmpty()) {
            return;
        }
        for (UUID id : new ArrayList<>(activeCooks)) {
            Entity entity = Bukkit.getEntity(id);
            if (entity == null) {
                continue;
            }
            if (!(entity instanceof Interaction oven) || !isOven(oven)) {
                activeCooks.remove(id);
                continue;
            }
            if (finishIfDue(oven)) {
                continue;
            }
            if (state(oven) != State.COOKING) {
                activeCooks.remove(id);
                continue;
            }
            Location top = oven.getLocation().clone().add(0.0, 1.05, 0.0);
            World world = top.getWorld();
            world.spawnParticle(Particle.FLAME, top, 2, 0.2, 0.03, 0.2, 0.004);
            world.spawnParticle(Particle.SMOKE, top.clone().add(0.0, 0.12, 0.0), 1, 0.12, 0.02, 0.12, 0.008);
            if (ThreadLocalRandom.current().nextFloat() < 0.3F) {
                world.playSound(top, Sound.BLOCK_CAMPFIRE_CRACKLE, SoundCategory.BLOCKS, 0.3F, 1.5F);
            }
        }
    }

    /** Forgets tracked cooks on plugin disable. The station state stays in the oven's persistent data. */
    public void shutdown() {
        activeCooks.clear();
    }

    /** Number of ovens currently tracked for cooking particles and the ready check. */
    public int trackedCooks() {
        return activeCooks.size();
    }

    private ItemStack decode(byte[] bytes) {
        if (bytes == null || bytes.length == 0) {
            return null;
        }
        try {
            ItemStack stack = ItemStack.deserializeBytes(bytes);
            return stack.getType().isAir() ? null : stack;
        } catch (RuntimeException exception) {
            logger.warning("Could not read an oven ingredient slot: " + exception.getMessage());
            return null;
        }
    }

    private static boolean isMarked(Entity entity) {
        return entity != null
            && OVEN_MARKER_VALUE.equals(entity.getPersistentDataContainer().get(MARKER_KEY, PersistentDataType.STRING));
    }
}
