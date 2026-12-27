package com.neto.diosesmitologicos.entity;

import com.neto.diosesmitologicos.GodType;
import com.neto.diosesmitologicos.ModItems;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityDimensions;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.entity.Pose;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.world.entity.ai.goal.RandomLookAroundGoal;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.Arrow;
import net.minecraft.world.entity.projectile.SmallFireball;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.registries.ForgeRegistries;

/**
 * Jefe generico para los 15 dioses: estadisticas, ataque especial, loot y
 * arma salen de GodType, asi un solo codigo sirve para todos.
 */
public class GodBossEntity extends Monster {
    private final GodType godType;
    private final ServerBossEvent bossEvent;
    private int abilityCooldown = 60;

    public GodBossEntity(EntityType<? extends GodBossEntity> type, Level level) {
        super(type, level);
        this.godType = GodType.fromEntityType(type);
        this.bossEvent = new ServerBossEvent(
                Component.translatable("entity.diosesmitologicos." + godType.id()),
                godType.barColor(),
                ServerBossEvent.BossBarOverlay.PROGRESS);
    }

    public GodType getGodType() {
        return godType;
    }

    public static AttributeSupplier.Builder createAttributes(GodType type) {
        return Mob.createMobAttributes()
                .add(Attributes.MAX_HEALTH, type.hp())
                .add(Attributes.MOVEMENT_SPEED, type.speed())
                .add(Attributes.ATTACK_DAMAGE, type.damage())
                .add(Attributes.ARMOR, 8.0D)
                .add(Attributes.FOLLOW_RANGE, 64.0D)
                .add(Attributes.KNOCKBACK_RESISTANCE, 0.9D);
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(1, new MeleeAttackGoal(this, 1.0D, false));
        this.goalSelector.addGoal(2, new LookAtPlayerGoal(this, Player.class, 8.0F));
        this.goalSelector.addGoal(3, new RandomLookAroundGoal(this));
        this.targetSelector.addGoal(1, new NearestAttackableTargetGoal<>(this, Player.class, true));
        this.targetSelector.addGoal(2, new HurtByTargetGoal(this));
    }

    @Override
    public boolean doHurtTarget(Entity target) {
        boolean hurt = super.doHurtTarget(target);
        if (hurt && target instanceof LivingEntity living) {
            if (godType.hitEffect() != null) {
                living.addEffect(new MobEffectInstance(
                        godType.hitEffect(), godType.effectDuration(), godType.effectAmplifier()));
            }
            if (godType.id().equals("anubis")) {
                this.heal(2.0F);
            }
        }
        return hurt;
    }

    /** Los dioses no reciben dano de rayos ni de caida (sus propios ataques). */
    @Override
    public boolean hurt(DamageSource source, float amount) {
        if (source.is(DamageTypeTags.IS_LIGHTNING) || source.is(DamageTypeTags.IS_FALL)) {
            return false;
        }
        return super.hurt(source, amount);
    }

    @Override
    public EntityDimensions getDimensions(Pose pose) {
        return super.getDimensions(pose).scale(godType.scale());
    }

    @Override
    public boolean removeWhenFarAway(double distanceToClosestPlayer) {
        return false;
    }

    @Override
    public void startSeenByPlayer(ServerPlayer player) {
        super.startSeenByPlayer(player);
        bossEvent.addPlayer(player);
    }

    @Override
    public void stopSeenByPlayer(ServerPlayer player) {
        super.stopSeenByPlayer(player);
        bossEvent.removePlayer(player);
    }

    @Override
    public void aiStep() {
        super.aiStep();
        bossEvent.setProgress(this.getHealth() / this.getMaxHealth());
        if (this.level().isClientSide()) {
            return;
        }
        if (this.abilityCooldown > 0) {
            this.abilityCooldown--;
            return;
        }
        LivingEntity target = this.getTarget();
        if (target != null && target.isAlive()
                && this.distanceToSqr(target) < 32.0D * 32.0D
                && this.hasLineOfSight(target)) {
            this.useAbility(target);
            this.abilityCooldown = godType.abilityCooldown();
        }
    }

    /** Ataque especial de cada dios, segun su deidad. */
    private void useAbility(LivingEntity target) {
        switch (godType.ability()) {
            case "lightning" -> {
                for (int i = 0; i < 3; i++) {
                    this.strikeLightning(target.getX() + this.random.nextInt(5) - 2,
                            target.getY(), target.getZ() + this.random.nextInt(5) - 2);
                }
            }
            case "summon_drowned" -> this.summonMinions(EntityType.DROWNED, 2);
            case "soul_drain" -> {
                target.hurt(this.damageSources().magic(), 8.0F);
                this.heal(8.0F);
                this.particles(ParticleTypes.SOUL, target.getX(), target.getEyeY(), target.getZ(), 20);
                this.playSound(SoundEvents.EVOKER_CAST_SPELL, 1.0F, 0.8F);
            }
            case "spear_volley" -> {
                for (int i = 0; i < 3; i++) {
                    this.shootArrow(target, 2.0F);
                }
            }
            case "shockwave" -> {
                if (this.distanceToSqr(target) < 7.0D * 7.0D) {
                    List<Player> players = this.level().getEntitiesOfClass(
                            Player.class, this.getBoundingBox().inflate(7.0D));
                    for (Player player : players) {
                        Vec3 away = player.position().subtract(this.position());
                        double len = Math.max(0.1D, away.horizontalDistance());
                        player.push(away.x / len * 1.2D, 0.6D, away.z / len * 1.2D);
                        player.hurtMarked = true;
                        player.hurt(this.damageSources().mobAttack(this), 10.0F);
                    }
                    this.level().playSound(null, this.blockPosition(),
                            SoundEvents.LIGHTNING_BOLT_THUNDER, SoundSource.HOSTILE, 1.0F, 1.0F);
                    this.particles(ParticleTypes.ELECTRIC_SPARK, this.getX(), this.getY() + 1.0D, this.getZ(), 40);
                } else {
                    this.strikeLightning(target.getX(), target.getY(), target.getZ());
                }
            }
            case "teleport_strike" -> {
                Vec3 look = target.getLookAngle();
                this.teleportTo(target.getX() - look.x * 2.5D, target.getY(), target.getZ() - look.z * 2.5D);
                target.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 40, 0));
                this.playSound(SoundEvents.ENDERMAN_TELEPORT, 1.0F, 1.0F);
                this.particles(ParticleTypes.PORTAL, this.getX(), this.getEyeY(), this.getZ(), 30);
            }
            case "fireballs" -> {
                for (float angle : new float[]{-0.15F, 0.0F, 0.15F}) {
                    this.shootFireball(target, angle);
                }
            }
            case "summon_husks" -> this.summonMinions(EntityType.HUSK, 2);
            case "levitation_wind" -> {
                target.addEffect(new MobEffectInstance(MobEffects.LEVITATION, 70, 0));
                Vec3 away = target.position().subtract(this.position());
                double len = Math.max(0.1D, away.horizontalDistance());
                target.push(away.x / len * 0.8D, 0.5D, away.z / len * 0.8D);
                target.hurtMarked = true;
                this.particles(ParticleTypes.CLOUD, target.getX(), target.getY() + 1.0D, target.getZ(), 25);
                this.playSound(SoundEvents.PHANTOM_FLAP, 1.0F, 0.8F);
            }
            case "lightning_rain" -> {
                for (int i = 0; i < 5; i++) {
                    this.strikeLightning(target.getX() + this.random.nextInt(11) - 5,
                            target.getY(), target.getZ() + this.random.nextInt(11) - 5);
                }
            }
            case "solar_flare" -> {
                target.setSecondsOnFire(5);
                target.addEffect(new MobEffectInstance(MobEffects.BLINDNESS, 50, 0));
                this.shootFireball(target, 0.0F);
                this.particles(ParticleTypes.FLAME, target.getX(), target.getEyeY(), target.getZ(), 25);
            }
            case "dash_strike" -> {
                Vec3 dir = target.position().subtract(this.position()).normalize();
                this.setDeltaMovement(dir.x * 1.4D, 0.45D, dir.z * 1.4D);
                this.hurtMarked = true;
                this.strikeLightning(target.getX(), target.getY(), target.getZ());
                this.playSound(SoundEvents.TRIDENT_THROW, 1.0F, 0.9F);
            }
            case "aegis_guard" -> {
                this.addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 200, 1));
                this.addEffect(new MobEffectInstance(MobEffects.ABSORPTION, 200, 2));
                this.particles(ParticleTypes.END_ROD, this.getX(), this.getEyeY(), this.getZ(), 30);
                this.playSound(SoundEvents.ANVIL_LAND, 0.8F, 1.2F);
            }
            case "third_eye" -> {
                target.hurt(this.damageSources().magic(), 12.0F);
                target.setSecondsOnFire(8);
                Vec3 away = target.position().subtract(this.position());
                double len = Math.max(0.1D, away.horizontalDistance());
                target.push(away.x / len * 1.0D, 0.4D, away.z / len * 1.0D);
                target.hurtMarked = true;
                this.particles(ParticleTypes.FLAME, target.getX(), target.getEyeY(), target.getZ(), 35);
                this.playSound(SoundEvents.BLAZE_SHOOT, 1.0F, 0.6F);
            }
            case "summon_skeletons" -> this.summonMinions(EntityType.SKELETON, 2);
            default -> {
            }
        }
    }

    private void strikeLightning(double x, double y, double z) {
        LightningBolt bolt = EntityType.LIGHTNING_BOLT.create(this.level());
        if (bolt != null) {
            bolt.moveTo(x, y, z);
            this.level().addFreshEntity(bolt);
        }
    }

    private void summonMinions(EntityType<? extends Mob> minionType, int count) {
        long nearby = this.level().getEntitiesOfClass(Mob.class, this.getBoundingBox().inflate(32.0D),
                e -> e.getType() == minionType).size();
        if (nearby >= 6) {
            return;
        }
        for (int i = 0; i < count; i++) {
            BlockPos pos = this.blockPosition().offset(
                    this.random.nextInt(5) - 2, 0, this.random.nextInt(5) - 2);
            minionType.spawn((ServerLevel) this.level(), (ItemStack) null, (Player) null, pos,
                    MobSpawnType.TRIGGERED, true, true);
        }
        this.playSound(SoundEvents.EVOKER_CAST_SPELL, 1.0F, 1.0F);
        this.particles(ParticleTypes.SOUL, this.getX(), this.getEyeY(), this.getZ(), 20);
    }

    private void shootArrow(LivingEntity target, float inaccuracy) {
        Arrow arrow = new Arrow(this.level(), this);
        arrow.setPos(this.getX(), this.getEyeY() - 0.1D, this.getZ());
        double dx = target.getX() - this.getX();
        double dy = target.getEyeY() - arrow.getY();
        double dz = target.getZ() - this.getZ();
        double dist = Math.sqrt(dx * dx + dz * dz);
        arrow.shoot(dx, dy + dist * 0.05D, dz, 2.5F, inaccuracy);
        arrow.setBaseDamage(10.0D);
        this.level().addFreshEntity(arrow);
        this.playSound(SoundEvents.ARROW_SHOOT, 1.0F, 0.9F);
    }

    private void shootFireball(LivingEntity target, float angleOffset) {
        Vec3 dir = target.getEyePosition().subtract(this.getEyePosition()).normalize().yRot(angleOffset);
        SmallFireball fireball = new SmallFireball(this.level(), this, dir.x, dir.y, dir.z);
        fireball.setPos(this.getX(), this.getEyeY(), this.getZ());
        this.level().addFreshEntity(fireball);
        this.playSound(SoundEvents.BLAZE_SHOOT, 1.0F, 0.9F);
    }

    private void particles(ParticleOptions options, double x, double y, double z, int count) {
        if (this.level() instanceof ServerLevel server) {
            server.sendParticles(options, x, y, z, count, 0.5D, 0.5D, 0.5D, 0.05D);
        }
    }

    @Override
    protected void dropCustomDeathLoot(DamageSource source, int looting, boolean recentlyHit) {
        super.dropCustomDeathLoot(source, looting, recentlyHit);
        // El arma legendaria del dios siempre cae al derrotarlo.
        this.spawnAtLocation(ModItems.WEAPONS.get(godType).get(), 1);
        for (GodType.LootEntry entry : godType.loot()) {
            Item item = ForgeRegistries.ITEMS.getValue(new ResourceLocation(entry.itemId()));
            if (item == null) {
                continue;
            }
            int count = entry.min() + this.random.nextInt(entry.max() - entry.min() + 1);
            this.spawnAtLocation(item, count);
        }
    }
}
