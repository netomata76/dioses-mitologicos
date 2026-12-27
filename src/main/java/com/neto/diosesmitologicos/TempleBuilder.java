package com.neto.diosesmitologicos;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.ChestBlockEntity;
import net.minecraftforge.registries.ForgeRegistries;

/**
 * Construye el templo/dungeon de un dios: plataforma 15x15 con pilares,
 * paredes, techo, altar, cofre con tesoro y entrada mirando al jugador.
 * Los bloques salen de la paleta del dios (piso, pilar, pared, acento, luz).
 * OJO: reemplaza los bloques del area; usalo en un lugar plano y abierto.
 */
public class TempleBuilder {
    private static final int R = 7;

    private TempleBuilder() {
    }

    /** Construye el templo y devuelve donde debe aparecer el jefe. */
    public static BlockPos build(ServerLevel level, BlockPos center, Direction forward, GodType type) {
        Block floor = block(type.palette()[0]);
        Block pillar = block(type.palette()[1]);
        Block wall = block(type.palette()[2]);
        Block accent = block(type.palette()[3]);
        Block light = block(type.palette()[4]);

        // Despeja el interior (aire) para que quepan el jefe y el jugador.
        for (int u = -R; u <= R; u++) {
            for (int v = -R; v <= R; v++) {
                for (int dy = 0; dy <= R; dy++) {
                    set(level, center, forward, u, dy, v, Blocks.AIR);
                }
            }
        }

        // Piso con borde de acento y cruz central.
        for (int u = -R; u <= R; u++) {
            for (int v = -R; v <= R; v++) {
                boolean border = Math.abs(u) == R || Math.abs(v) == R;
                boolean cross = (u == 0 && Math.abs(v) <= 1) || (v == 0 && Math.abs(u) <= 1);
                boolean altarFloor = Math.abs(u) <= 1 && v >= 4 && v <= 6;
                set(level, center, forward, u, -1, v,
                        (border || cross || altarFloor) ? accent : floor);
            }
        }

        // Pared trasera y laterales (altura 5) con remate de acento.
        for (int u = -R; u <= R; u++) {
            for (int dy = 0; dy <= 4; dy++) {
                set(level, center, forward, u, dy, R, wall);
            }
            set(level, center, forward, u, 5, R, accent);
        }
        for (int v = -R + 1; v <= R - 1; v++) {
            for (int dy = 0; dy <= 4; dy++) {
                set(level, center, forward, -R, dy, v, wall);
                set(level, center, forward, R, dy, v, wall);
            }
            set(level, center, forward, -R, 5, v, accent);
            set(level, center, forward, R, 5, v, accent);
        }

        // Pared frontal con entrada de 3 de ancho y dintel de acento.
        for (int u = -R; u <= R; u++) {
            if (Math.abs(u) <= 1) {
                continue;
            }
            for (int dy = 0; dy <= 3; dy++) {
                set(level, center, forward, u, dy, -R, wall);
            }
        }
        for (int u = -1; u <= 1; u++) {
            set(level, center, forward, u, 4, -R, accent);
        }

        // Pilares: esquinas, laterales, traseros y flanqueando la entrada.
        int[][] pillars = {
                {-R, -R}, {R, -R}, {-R, R}, {R, R},
                {-R, 0}, {R, 0}, {-3, R}, {3, R}, {-2, -R}, {2, -R}};
        for (int[] p : pillars) {
            for (int dy = 0; dy <= 5; dy++) {
                set(level, center, forward, p[0], dy, p[1], pillar);
            }
        }

        // Techo con borde de acento y luces incrustadas.
        for (int u = -R; u <= R; u++) {
            for (int v = -R; v <= R; v++) {
                boolean border = Math.abs(u) == R || Math.abs(v) == R;
                boolean lamp = (Math.abs(u) == 4 && Math.abs(v) == 4)
                        || (u == 0 && Math.abs(v) == 4)
                        || (Math.abs(u) == 4 && v == 0);
                set(level, center, forward, u, 6, v, lamp ? light : (border ? accent : wall));
            }
        }

        // Luces en las esquinas interiores.
        set(level, center, forward, -5, 0, -5, light);
        set(level, center, forward, 5, 0, -5, light);
        set(level, center, forward, -5, 0, 5, light);
        set(level, center, forward, 5, 0, 5, light);

        // Altar al fondo con luz encima y cofre con tesoro detras.
        for (int u = -1; u <= 1; u++) {
            set(level, center, forward, u, 0, 5, accent);
        }
        set(level, center, forward, 0, 1, 5, light);
        BlockPos chestPos = local(center, forward, 0, 0, 6);
        level.setBlock(chestPos, Blocks.CHEST.defaultBlockState(), 3);
        BlockEntity blockEntity = level.getBlockEntity(chestPos);
        if (blockEntity instanceof ChestBlockEntity chest) {
            int slot = 0;
            for (GodType.LootEntry entry : type.chestLoot()) {
                Item item = ForgeRegistries.ITEMS.getValue(new ResourceLocation(entry.itemId()));
                if (item != null && slot < chest.getContainerSize()) {
                    chest.setItem(slot++, new ItemStack(item, entry.min()));
                }
            }
        }

        // Camino de entrada y postes con luz afuera.
        for (int u = -1; u <= 1; u++) {
            set(level, center, forward, u, -1, -R - 1, accent);
            set(level, center, forward, u, -1, -R - 2, accent);
        }
        for (int side : new int[]{-2, 2}) {
            set(level, center, forward, side, 0, -R - 1, pillar);
            set(level, center, forward, side, 1, -R - 1, pillar);
            set(level, center, forward, side, 2, -R - 1, light);
        }

        return local(center, forward, 0, 0, 2);
    }

    private static BlockPos local(BlockPos center, Direction forward, int u, int dy, int v) {
        Direction right = forward.getClockWise();
        return center.offset(
                right.getStepX() * u + forward.getStepX() * v,
                dy,
                right.getStepZ() * u + forward.getStepZ() * v);
    }

    private static void set(ServerLevel level, BlockPos center, Direction forward,
                            int u, int dy, int v, Block block) {
        level.setBlock(local(center, forward, u, dy, v), block.defaultBlockState(), 3);
    }

    private static Block block(String id) {
        Block block = ForgeRegistries.BLOCKS.getValue(new ResourceLocation(id));
        return block != null ? block : Blocks.STONE;
    }
}
