package com.waltersplayz.tastytreats;

import java.util.List;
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
 * Connects block, entity, and interaction events to the placeable Block of Cheese.
 *
 * <ul>
 *   <li>Right-clicking the top of a solid block with a Block of Cheese places a
 *       cheese block (7 slices) in the air cell above it.</li>
 *   <li>Right-clicking the placed cheese eats one slice and applies the effect.</li>
 *   <li>Left-clicking (attacking) the placed cheese breaks it. A full block
 *       drops the item; a partly eaten block drops nothing, like cake.</li>
 *   <li>A placed cheese breaks when its support is removed or moved, when a
 *       block or liquid tries to take its cell, or when an explosion reaches
 *       the block below it.</li>
 * </ul>
 */
public final class CheeseBlockListener implements Listener {

    private final FoodService foodService;
    private final CheeseBlockService cheeseBlocks;
    private final OvenService ovenService;

    public CheeseBlockListener(FoodService foodService, CheeseBlockService cheeseBlocks, OvenService ovenService) {
        this.foodService = foodService;
        this.cheeseBlocks = cheeseBlocks;
        this.ovenService = ovenService;
    }

    /** Places a cheese block when a player right-clicks the top of a solid block with Block of Cheese in hand. */
    @EventHandler(priority = EventPriority.HIGH)
    public void onPlayerInteract(PlayerInteractEvent event) {
        if (event.getAction() != org.bukkit.event.block.Action.RIGHT_CLICK_BLOCK || event.getHand() != EquipmentSlot.HAND) {
            return;
        }
        if (event.isCancelled()) {
            return;
        }
        Block clicked = event.getClickedBlock();
        if (clicked == null || event.getBlockFace() != BlockFace.UP) {
            return;
        }
        Player player = event.getPlayer();
        GameMode gameMode = player.getGameMode();
        if (gameMode != GameMode.SURVIVAL && gameMode != GameMode.CREATIVE) {
            return;
        }
        if (foodService.identify(event.getItem()).orElse(null) != FoodType.BLOCK_OF_CHEESE) {
            return;
        }
        Block target = clicked.getRelative(BlockFace.UP);
        if (!cheeseBlocks.canPlaceAt(target)) {
            return;
        }
        // An oven takes its own cell and the cell above it (for the pan); no cheese goes there.
        if (ovenService.findOvenAt(target).isPresent() || ovenService.findOvenAt(clicked).isPresent()) {
            return;
        }
        event.setCancelled(true);
        Interaction placed = cheeseBlocks.place(target);
        if (placed == null) {
            return;
        }
        if (gameMode != GameMode.CREATIVE) {
            consumeHeldItem(player);
        }
        Location soundLocation = target.getLocation().add(0.5, 0.5, 0.5);
        target.getWorld().playSound(soundLocation, Sound.BLOCK_SLIME_BLOCK_PLACE, SoundCategory.BLOCKS, 0.7F, 1.35F);
    }

    /** Eats one slice when a player right-clicks a placed cheese block. */
    @EventHandler(ignoreCancelled = true)
    public void onPlayerInteractAtEntity(PlayerInteractAtEntityEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) {
            return;
        }
        Entity clicked = event.getRightClicked();
        if (!cheeseBlocks.isCheese(clicked)) {
            return;
        }
        event.setCancelled(true);
        if (event.getPlayer().getGameMode() == GameMode.SPECTATOR) {
            return;
        }
        cheeseBlocks.eat(event.getPlayer(), (Interaction) clicked);
    }

    /** Breaks a placed cheese block when a player attacks (left-clicks) it. */
    @EventHandler(ignoreCancelled = true)
    public void onEntityDamageByEntity(EntityDamageByEntityEvent event) {
        if (!cheeseBlocks.isCheese(event.getEntity()) || !(event.getDamager() instanceof Player player)) {
            return;
        }
        event.setCancelled(true);
        GameMode gameMode = player.getGameMode();
        if (gameMode != GameMode.SURVIVAL && gameMode != GameMode.CREATIVE) {
            return;
        }
        cheeseBlocks.breakCheese((Interaction) event.getEntity(), gameMode != GameMode.CREATIVE);
    }

    /** Keeps the cell free while a cheese block is there, like a real block would. */
    @EventHandler(ignoreCancelled = true)
    public void onBlockPlace(BlockPlaceEvent event) {
        if (cheeseBlocks.findCheeseAt(event.getBlockPlaced()).isPresent()) {
            event.setCancelled(true);
        }
    }

    /** Breaks the cheese block on top of a broken block. */
    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBlockBreak(BlockBreakEvent event) {
        Block broken = event.getBlock();
        cheeseBlocks.breakAt(broken.getRelative(BlockFace.UP), true);
        cheeseBlocks.breakAt(broken, true);
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onEntityExplode(EntityExplodeEvent event) {
        breakCheesesAbove(event.blockList());
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBlockExplode(BlockExplodeEvent event) {
        breakCheesesAbove(event.blockList());
    }

    private void breakCheesesAbove(List<Block> destroyed) {
        for (Block block : destroyed) {
            cheeseBlocks.breakAt(block.getRelative(BlockFace.UP), true);
            cheeseBlocks.breakAt(block, true);
        }
    }

    /** Liquid flowing into the cheese cell washes the cheese away. */
    @EventHandler(ignoreCancelled = true)
    public void onBlockFromTo(BlockFromToEvent event) {
        if (event.getBlock().isLiquid()) {
            cheeseBlocks.breakAt(event.getToBlock(), true);
        }
    }

    /**
     * A piston that moves the support block, pushes a block into the cheese
     * cell, or extends its head into the cheese breaks the cheese.
     */
    @EventHandler(ignoreCancelled = true)
    public void onPistonExtend(BlockPistonExtendEvent event) {
        BlockFace facing = pistonFacing(event.getBlock(), event.getDirection());
        for (Block moved : event.getBlocks()) {
            cheeseBlocks.breakAt(moved.getRelative(BlockFace.UP), true);
            cheeseBlocks.breakAt(moved.getRelative(facing), true);
        }
        cheeseBlocks.breakAt(event.getBlock().getRelative(facing), true);
    }

    /** A piston that pulls the support block away or pulls a block into the cheese cell breaks the cheese. */
    @EventHandler(ignoreCancelled = true)
    public void onPistonRetract(BlockPistonRetractEvent event) {
        BlockFace facing = pistonFacing(event.getBlock(), event.getDirection());
        BlockFace pullDirection = facing.getOppositeFace();
        for (Block moved : event.getBlocks()) {
            cheeseBlocks.breakAt(moved.getRelative(BlockFace.UP), true);
            cheeseBlocks.breakAt(moved.getRelative(pullDirection), true);
        }
        cheeseBlocks.breakAt(event.getBlock().getRelative(facing), true);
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
}
