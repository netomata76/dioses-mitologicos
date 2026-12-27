package com.neto.diosesmitologicos.item;

import com.google.common.collect.ImmutableMultimap;
import com.google.common.collect.Multimap;
import com.neto.diosesmitologicos.GodType;
import java.util.List;
import javax.annotation.Nullable;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.entity.projectile.Arrow;
import net.minecraft.world.entity.projectile.SmallFireball;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/**
 * Arma legendaria de un dios: pega fuerte cuerpo a cuerpo y con clic
 * derecho usa el poder de su deidad (rayos, fuego, teletransporte, etc.).
 */
public class GodWeaponItem extends Item {
    private final GodType godType;
    private final Multimap<Attribute, AttributeModifier> modifiers;

    public GodWeaponItem(GodType godType, Properties properties) {
        super(properties);
        this.godType = godType;
        ImmutableMultimap.Builder<Attribute, AttributeModifier> builder = ImmutableMultimap.builder();
        builder.put(Attributes.ATTACK_DAMAGE, new AttributeModifier(
                BASE_ATTACK_DAMAGE_UUID, "Weapon modifier",
                godType.weaponDamage() - 1.0D, AttributeModifier.Operation.ADDITION));
        builder.put(Attributes.ATTACK_SPEED, new AttributeModifier(
                BASE_ATTACK_SPEED_UUID, "Weapon modifier",
                godType.weaponSpeed(), AttributeModifier.Operation.ADDITION));
        this.modifiers = builder.build();
    }

    @Override
    public Multimap<Attribute, AttributeModifier> getDefaultAttributeModifiers(EquipmentSlot slot) {
        return slot == EquipmentSlot.MAINHAND ? this.modifiers : super.getDefaultAttributeModifiers(slot);
    }

    @Override
    public boolean isFoil(ItemStack stack) {
        return true;
    }

    @Override
    public boolean hurtEnemy(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        switch (godType.id()) {
            case "anubis" -> attacker.heal(1.5F);
            case "hades" -> target.addEffect(new MobEffectInstance(MobEffects.WITHER, 80, 0));
            case "loki" -> target.addEffect(new MobEffectInstance(MobEffects.POISON, 60, 0));
            default -> {
            }
        }
        return true;
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (player.getCooldowns().isOnCooldown(this)) {
            return InteractionResultHolder.fail(stack);
        }
        if (!level.isClientSide()) {
            boolean success = this.usePower(level, player);
            if (!success) {
                return InteractionResultHolder.fail(stack);
            }
            player.getCooldowns().addCooldown(this, godType.weaponCooldown());
        }
        return InteractionResultHolder.sidedSuccess(stack, level.isClientSide());
    }

    /** Poder del arma segun el dios. Devuelve false si no se pudo usar. */
    private boolean usePower(Level level, Player player) {
        switch (godType.id()) {
            case "zeus", "thor" -> {
                HitResult hit = player.pick(32.0D, 1.0F, false);
                Vec3 pos = hit.getLocation();
                this.strikeLightning(level, pos.x, pos.y, pos.z);
            }
            case "poseidon" -> {
                List<LivingEntity> nearby = level.getEntitiesOfClass(LivingEntity.class,
                        player.getBoundingBox().inflate(6.0D), e -> e != player && e.isAlive());
                for (LivingEntity entity : nearby) {
                    Vec3 away = entity.position().subtract(player.position());
                    double len = Math.max(0.1D, away.horizontalDistance());
                    entity.push(away.x / len * 1.4D, 0.5D, away.z / len * 1.4D);
                    entity.hurtMarked = true;
                    entity.hurt(player.damageSources().playerAttack(player), 4.0F);
                }
                this.particles(level, ParticleTypes.SPLASH, player, 40);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.GENERIC_SPLASH, SoundSource.PLAYERS, 1.0F, 0.9F);
            }
            case "hades" -> {
                player.addEffect(new MobEffectInstance(MobEffects.INVISIBILITY, 100, 0));
                player.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 100, 1));
                this.particles(level, ParticleTypes.SOUL, player, 25);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.EVOKER_CAST_SPELL, SoundSource.PLAYERS, 1.0F, 0.8F);
            }
            case "odin" -> {
                Arrow arrow = new Arrow(level, player);
                arrow.shootFromRotation(player, player.getXRot(), player.getYRot(), 0.0F, 3.5F, 0.0F);
                arrow.setBaseDamage(14.0D);
                arrow.pickup = AbstractArrow.Pickup.CREATIVE_ONLY;
                level.addFreshEntity(arrow);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.ARROW_SHOOT, SoundSource.PLAYERS, 1.0F, 0.9F);
            }
            case "loki" -> {
                Vec3 look = player.getLookAngle();
                BlockPos feet = BlockPos.containing(
                        player.getX() + look.x * 7.0D, player.getY(), player.getZ() + look.z * 7.0D);
                boolean teleported = false;
                for (int dy = 2; dy >= -3 && !teleported; dy--) {
                    BlockPos pos = feet.above(dy);
                    if (level.getBlockState(pos).isAir()
                            && level.getBlockState(pos.above()).isAir()
                            && !level.getBlockState(pos.below()).isAir()) {
                        player.teleportTo(pos.getX() + 0.5D, pos.getY(), pos.getZ() + 0.5D);
                        teleported = true;
                    }
                }
                if (!teleported) {
                    return false;
                }
                this.particles(level, ParticleTypes.PORTAL, player, 30);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.ENDERMAN_TELEPORT, SoundSource.PLAYERS, 1.0F, 1.0F);
            }
            case "ra" -> {
                Vec3 look = player.getLookAngle();
                SmallFireball fireball = new SmallFireball(level, player, look.x, look.y, look.z);
                fireball.setPos(player.getX() + look.x, player.getEyeY() + look.y, player.getZ() + look.z);
                level.addFreshEntity(fireball);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.0F, 0.9F);
            }
            case "anubis" -> {
                List<LivingEntity> nearby = level.getEntitiesOfClass(LivingEntity.class,
                        player.getBoundingBox().inflate(6.0D), e -> e != player && e.isAlive());
                for (LivingEntity entity : nearby) {
                    entity.addEffect(new MobEffectInstance(MobEffects.WITHER, 100, 1));
                }
                this.particles(level, ParticleTypes.SOUL, player, 30);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.WITHER_SHOOT, SoundSource.PLAYERS, 0.8F, 1.0F);
            }
            case "quetzalcoatl" -> {
                player.setDeltaMovement(player.getDeltaMovement().x, 1.25D, player.getDeltaMovement().z);
                player.hurtMarked = true;
                player.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 240, 0));
                this.particles(level, ParticleTypes.CLOUD, player, 25);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.BAT_TAKEOFF, SoundSource.PLAYERS, 1.0F, 0.9F);
            }
            case "tlaloc" -> {
                if (level instanceof ServerLevel server) {
                    server.setWeatherParameters(0, 6000, true, true);
                }
                for (int i = 0; i < 4; i++) {
                    double angle = player.getRandom().nextDouble() * Math.PI * 2.0D;
                    double dist = 6.0D + player.getRandom().nextDouble() * 6.0D;
                    this.strikeLightning(level,
                            player.getX() + Math.cos(angle) * dist,
                            player.getY(),
                            player.getZ() + Math.sin(angle) * dist);
                }
            }
            case "amaterasu" -> {
                List<Monster> monsters = level.getEntitiesOfClass(Monster.class,
                        player.getBoundingBox().inflate(8.0D), Monster::isAlive);
                for (Monster monster : monsters) {
                    monster.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 100, 0));
                    monster.setSecondsOnFire(5);
                }
                this.particles(level, ParticleTypes.FLAME, player, 40);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.EVOKER_CAST_SPELL, SoundSource.PLAYERS, 1.0F, 1.1F);
            }
            case "susanoo" -> {
                Vec3 look = player.getLookAngle();
                player.setDeltaMovement(look.x * 1.6D, 0.35D, look.z * 1.6D);
                player.hurtMarked = true;
                this.particles(level, ParticleTypes.SPLASH, player, 25);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.TRIDENT_RIPTIDE_1, SoundSource.PLAYERS, 1.0F, 1.0F);
            }
            case "atenea" -> {
                player.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 200, 1));
                player.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 200, 1));
                this.particles(level, ParticleTypes.END_ROD, player, 30);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.ANVIL_LAND, SoundSource.PLAYERS, 0.8F, 1.2F);
            }
            case "shiva" -> {
                Vec3 look = player.getLookAngle();
                List<LivingEntity> nearby = level.getEntitiesOfClass(LivingEntity.class,
                        player.getBoundingBox().inflate(10.0D), e -> e != player && e.isAlive());
                for (LivingEntity entity : nearby) {
                    Vec3 to = entity.position().subtract(player.position());
                    if (to.lengthSqr() > 0.01D && to.normalize().dot(look) > 0.6D) {
                        entity.hurt(player.damageSources().playerAttack(player), 10.0F);
                        entity.setSecondsOnFire(6);
                    }
                }
                this.particles(level, ParticleTypes.FLAME, player, 40);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.0F, 0.7F);
            }
            case "huitzilopochtli" -> {
                List<LivingEntity> nearby = level.getEntitiesOfClass(LivingEntity.class,
                        player.getBoundingBox().inflate(6.0D), e -> e != player && e.isAlive());
                for (LivingEntity entity : nearby) {
                    Vec3 away = entity.position().subtract(player.position());
                    double len = Math.max(0.1D, away.horizontalDistance());
                    entity.push(away.x / len * 1.2D, 0.5D, away.z / len * 1.2D);
                    entity.hurtMarked = true;
                    entity.hurt(player.damageSources().playerAttack(player), 6.0F);
                    entity.setSecondsOnFire(6);
                }
                this.particles(level, ParticleTypes.FLAME, player, 40);
                level.playSound(null, player.blockPosition(),
                        SoundEvents.BLAZE_SHOOT, SoundSource.PLAYERS, 1.0F, 0.9F);
            }
            default -> {
                return false;
            }
        }
        return true;
    }

    private void strikeLightning(Level level, double x, double y, double z) {
        LightningBolt bolt = EntityType.LIGHTNING_BOLT.create(level);
        if (bolt != null) {
            bolt.moveTo(x, y, z);
            level.addFreshEntity(bolt);
        }
    }

    private void particles(Level level, net.minecraft.core.particles.ParticleOptions options,
                           Player player, int count) {
        if (level instanceof ServerLevel server) {
            server.sendParticles(options, player.getX(), player.getEyeY(), player.getZ(),
                    count, 0.5D, 0.5D, 0.5D, 0.05D);
        }
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level level, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("item.diosesmitologicos." + godType.weaponId() + ".desc")
                .withStyle(ChatFormatting.GOLD));
    }
}
