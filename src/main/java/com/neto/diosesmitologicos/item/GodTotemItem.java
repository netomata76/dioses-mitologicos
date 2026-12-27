package com.neto.diosesmitologicos.item;

import com.neto.diosesmitologicos.GodType;
import com.neto.diosesmitologicos.ModEntities;
import com.neto.diosesmitologicos.TempleBuilder;
import com.neto.diosesmitologicos.entity.GodBossEntity;
import java.util.List;
import javax.annotation.Nullable;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.Level;

/**
 * Totem de un dios: al usarlo en el suelo construye su templo/dungeon
 * frente al jugador (con la entrada mirando hacia el) e invoca al jefe
 * adentro, junto a su altar.
 */
public class GodTotemItem extends Item {
    private final GodType godType;

    public GodTotemItem(GodType godType, Properties properties) {
        super(properties);
        this.godType = godType;
    }

    @Override
    public InteractionResult useOn(UseOnContext context) {
        Level level = context.getLevel();
        if (level.isClientSide()) {
            return InteractionResult.SUCCESS;
        }
        ServerLevel serverLevel = (ServerLevel) level;
        Player player = context.getPlayer();
        Direction forward = player != null ? player.getDirection() : Direction.SOUTH;
        BlockPos clicked = context.getClickedPos().relative(context.getClickedFace());
        BlockPos center = clicked.offset(forward.getStepX() * 10, 0, forward.getStepZ() * 10);

        BlockPos spawnPos = TempleBuilder.build(serverLevel, center, forward, godType);

        GodBossEntity boss = ModEntities.GODS.get(godType).get().create(serverLevel);
        if (boss == null) {
            return InteractionResult.FAIL;
        }
        boss.moveTo(spawnPos.getX() + 0.5D, spawnPos.getY(), spawnPos.getZ() + 0.5D,
                forward.getOpposite().toYRot(), 0.0F);
        serverLevel.addFreshEntity(boss);
        serverLevel.playSound(null, center, SoundEvents.WITHER_SPAWN, SoundSource.HOSTILE, 0.7F, 1.0F);

        if (player != null) {
            player.sendSystemMessage(Component.translatable(
                    "message.diosesmitologicos.temple",
                    Component.translatable("entity.diosesmitologicos." + godType.id())));
            if (!player.getAbilities().instabuild) {
                context.getItemInHand().shrink(1);
            }
        }
        return InteractionResult.CONSUME;
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level level, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.diosesmitologicos.god_totem.desc")
                .withStyle(ChatFormatting.GRAY));
        tooltip.add(Component.translatable("item.diosesmitologicos.god_totem.warn")
                .withStyle(ChatFormatting.RED));
    }
}
