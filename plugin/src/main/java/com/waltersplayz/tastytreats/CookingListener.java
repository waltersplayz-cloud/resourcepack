package com.waltersplayz.tastytreats;

import java.util.List;
import java.util.Map;
import java.util.Objects;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.Sound;
import org.bukkit.SoundCategory;
import org.bukkit.block.Block;
import org.bukkit.block.BlockFace;
import org.bukkit.block.data.Directional;
import org.bukkit.entity.Entity;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.block.BlockBreakEvent;
import org.bukkit.event.block.BlockExplodeEvent;
import org.bukkit.event.block.BlockFromToEvent;
import org.bukkit.event.block.BlockPistonExtendEvent;
import org.bukkit.event.block.BlockPistonRetractEvent;
import org.bukkit.event.block.BlockPlaceEvent;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityExplodeEvent;
import org.bukkit.event.player.PlayerInteractAtEntityEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.ItemStack;

/**
 * Connects block, entity, and interaction events to the Oven and Frying Pan.
 *
 * <ul>
 *   <li>Right-clicking the top of a solid block with an Oven places the oven
 *       there, with its door turned toward the player.</li>
 *   <li>Right-clicking an Oven with a Frying Pan sets the pan on top.</li>
 *   <li>Right-clicking an Oven that has a pan opens the cooking menu.</li>
 *   <li>Shift-right-clicking an Oven takes the pan back when the oven is empty.</li>
 *   <li>Left-clicking (attacking) an Oven breaks it, dropping the oven, the
 *       pan and anything inside.</li>
 *   <li>An oven breaks and drops its items when its support block is removed or
 *       moved, when a block or liquid tries to take its cell or the cell above
 *       it, or when an explosion reaches it.</li>
 * </ul>
 */
public final class CookingListener implements Listener {

    private final FoodService foodService;
    private final CookwareService cookwareService;
    private final OvenService ovenService;

    public CookingListener(FoodService foodService, CookwareService cookwareService, OvenService ovenService) {
        this.foodService = Objects.requireNonNull(foodService, "foodService");
        this.cookwareService = Objects.requireNonNull(cookwareService, "cookwareService");
        this.ovenService = Objects.requireNonNull(ovenService, "ovenService");
    }

    /** Places an oven when a player right-clicks the top of a solid block with an Oven in hand. */
    @EventHandler(priority = EventPriority.HIGH)
    public void onPlayerInteract(PlayerInteractEvent event) {
        if (event.getAction() != Action.RIGHT_CLICK_BLOCK || event.getHand() != EquipmentSlot.HAND || event.isCancelled()) {
            return;
        }
        Block clicked = event.getClickedBlock();
        if (clicked == null) {
            return;
        }
        CookwareType held = cookwareService.identify(event.getItem()).orElse(null);
        if (held == null) {
            return;
        }
        Player player = event.getPlayer();
        GameMode gameMode = player.getGameMode();
        if (gameMode != GameMode.SURVIVAL && gameMode != GameMode.CREATIVE) {
            return;
        }
        if (held == CookwareType.OVEN) {
            if (event.getBlockFace() != BlockFace.UP) {
                return;
            }
            Block target = clicked.getRelative(BlockFace.UP);
            if (!ovenService.canPlaceAt(target)) {
                return;
            }
            event.setCancelled(true);
            Interaction placed = ovenService.place(target, OvenService.facingYaw(player.getLocation().getYaw()));
            if (placed == null) {
                return;
            }
            if (gameMode != GameMode.CREATIVE) {
                consumeHeldItem(player);
            }
            Location soundLocation = target.getLocation().add(0.5, 0.5, 0.5);
            target.getWorld().playSound(soundLocation, Sound.BLOCK_METAL_PLACE, SoundCategory.BLOCKS, 0.8F, 0.9F);
            return;
        }
        // The pan only goes on an oven: explain that instead of doing nothing.
        if (held == CookwareType.PAN && event.getBlockFace() == BlockFace.UP && !player.isSneaking()) {
            player.sendActionBar(Component.text(
                "Put the Frying Pan on top of an Oven: right-click the Oven while holding it.",
                NamedTextColor.GOLD
            ));
        }
    }

    /** Places the pan, opens the menu, or takes the pan back, depending on the click on an oven. */
    @EventHandler(ignoreCancelled = true)
    public void onPlayerInteractAtEntity(PlayerInteractAtEntityEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) {
            return;
        }
        Entity clicked = event.getRightClicked();
        if (!ovenService.isOven(clicked)) {
            return;
        }
        event.setCancelled(true);
        Player player = event.getPlayer();
        if (player.getGameMode() == GameMode.SPECTATOR) {
            return;
        }
        Interaction oven = (Interaction) clicked;
        ovenService.sync(oven);
        CookwareType held = cookwareService.identify(player.getInventory().getItemInMainHand()).orElse(null);

        if (held == CookwareType.PAN && !ovenService.hasPan(oven)) {
            if (ovenService.attachPan(oven)) {
                if (player.getGameMode() != GameMode.CREATIVE) {
                    consumeHeldItem(player);
                }
                Location soundLocation = oven.getLocation().clone().add(0.0, 1.05, 0.0);
                oven.getWorld().playSound(soundLocation, Sound.BLOCK_METAL_PLACE, SoundCategory.BLOCKS, 0.8F, 1.4F);
                player.sendActionBar(Component.text("Frying Pan placed on the oven.", NamedTextColor.GRAY));
            }
            return;
        }

        if (player.isSneaking()) {
            if (!ovenService.hasPan(oven)) {
                player.sendActionBar(Component.text("Place a Frying Pan on the oven first.", NamedTextColor.GOLD));
                return;
            }
            if (ovenService.isBusy(oven)) {
                player.sendActionBar(CookMenuListener.busyMessage(ovenService.state(oven)));
                player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.7F, 1.0F);
                return;
            }
            if (ovenService.detachPan(oven)) {
                giveOrDrop(player, cookwareService.createItem(CookwareType.PAN, 1), oven.getLocation().clone().add(0.5, 1.0, 0.5));
                oven.getWorld().playSound(oven.getLocation(), Sound.ENTITY_ITEM_PICKUP, SoundCategory.PLAYERS, 0.7F, 0.9F);
                player.sendActionBar(Component.text("Took the Frying Pan back.", NamedTextColor.GRAY));
            }
            return;
        }

        if (!ovenService.hasPan(oven)) {
            player.sendActionBar(Component.text(
                "Place a Frying Pan on the oven first: right-click the oven while holding it.",
                NamedTextColor.GOLD
            ));
            return;
        }
        CookMenu.open(player, foodService, cookwareService, ovenService, oven);
    }

    /** Breaks an oven when a player attacks (left-clicks) it. */
    @EventHandler(ignoreCancelled = true)
    public void onEntityDamageByEntity(EntityDamageByEntityEvent event) {
        if (!ovenService.isOven(event.getEntity()) || !(event.getDamager() instanceof Player player)) {
            return;
        }
        event.setCancelled(true);
        GameMode gameMode = player.getGameMode();
        if (gameMode != GameMode.SURVIVAL && gameMode != GameMode.CREATIVE) {
            return;
        }
        ovenService.breakOven((Interaction) event.getEntity(), gameMode != GameMode.CREATIVE);
    }

    /** Keeps the oven's cell free, and the cell above it free for the pan, like a real block would. */
    @EventHandler(ignoreCancelled = true)
    public void onBlockPlace(BlockPlaceEvent event) {
        Block placed = event.getBlockPlaced();
        if (ovenService.findOvenAt(placed).isPresent() || ovenService.findOvenAt(placed.getRelative(BlockFace.DOWN)).isPresent()) {
            event.setCancelled(true);
        }
    }

    /** Breaks an oven on top of a broken block, or in the broken block's cell. */
    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBlockBreak(BlockBreakEvent event) {
        Block broken = event.getBlock();
        ovenService.breakAt(broken.getRelative(BlockFace.UP), true);
        ovenService.breakAt(broken, true);
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onEntityExplode(EntityExplodeEvent event) {
        breakOvens(event.blockList());
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBlockExplode(BlockExplodeEvent event) {
        breakOvens(event.blockList());
    }

    private void breakOvens(List<Block> destroyed) {
        for (Block block : destroyed) {
            ovenService.breakAt(block.getRelative(BlockFace.UP), true);
            ovenService.breakAt(block, true);
        }
    }

    /** Liquid flowing into the oven cell or the cell above the oven washes the oven away. */
    @EventHandler(ignoreCancelled = true)
    public void onBlockFromTo(BlockFromToEvent event) {
        if (event.getBlock().isLiquid()) {
            Block to = event.getToBlock();
            ovenService.breakAt(to, true);
            ovenService.breakAt(to.getRelative(BlockFace.DOWN), true);
        }
    }

    /**
     * A piston that moves the support block, pushes a block into the oven cell
     * or the cell above it, or extends into either cell breaks the oven.
     */
    @EventHandler(ignoreCancelled = true)
    public void onPistonExtend(BlockPistonExtendEvent event) {
        BlockFace facing = pistonFacing(event.getBlock(), event.getDirection());
        for (Block moved : event.getBlocks()) {
            Block destination = moved.getRelative(facing);
            ovenService.breakAt(moved.getRelative(BlockFace.UP), true);
            ovenService.breakAt(destination, true);
            ovenService.breakAt(destination.getRelative(BlockFace.DOWN), true);
        }
        Block destination = event.getBlock().getRelative(facing);
        ovenService.breakAt(destination, true);
        ovenService.breakAt(destination.getRelative(BlockFace.DOWN), true);
    }

    /**
     * A piston that pulls the support block away or pulls a block into the oven
     * cell or the cell above it breaks the oven.
     */
    @EventHandler(ignoreCancelled = true)
    public void onPistonRetract(BlockPistonRetractEvent event) {
        BlockFace facing = pistonFacing(event.getBlock(), event.getDirection());
        BlockFace pullDirection = facing.getOppositeFace();
        for (Block moved : event.getBlocks()) {
            Block destination = moved.getRelative(pullDirection);
            ovenService.breakAt(moved.getRelative(BlockFace.UP), true);
            ovenService.breakAt(destination, true);
            ovenService.breakAt(destination.getRelative(BlockFace.DOWN), true);
        }
        Block destination = event.getBlock().getRelative(facing);
        ovenService.breakAt(destination, true);
        ovenService.breakAt(destination.getRelative(BlockFace.DOWN), true);
    }

    private static BlockFace pistonFacing(Block piston, BlockFace fallback) {
        if (piston.getBlockData() instanceof Directional directional) {
            return directional.getFacing();
        }
        return fallback;
    }

    private static void consumeHeldItem(Player player) {
        ItemStack hand = player.getInventory().getItemInMainHand();
        if (hand.getAmount() <= 1) {
            player.getInventory().setItemInMainHand(null);
        } else {
            hand.setAmount(hand.getAmount() - 1);
            player.getInventory().setItemInMainHand(hand);
        }
    }

    private static void giveOrDrop(Player player, ItemStack stack, Location dropAt) {
        Map<Integer, ItemStack> leftovers = player.getInventory().addItem(stack);
        for (ItemStack leftover : leftovers.values()) {
            player.getWorld().dropItemNaturally(dropAt, leftover);
        }
    }
}
