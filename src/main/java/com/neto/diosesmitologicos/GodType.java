package com.neto.diosesmitologicos;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.registries.ForgeRegistries;

/**
 * Los 15 dioses mitologicos. Esta enum es la unica fuente de verdad: de aqui
 * salen las estadisticas, el ataque especial, el arma, la paleta de bloques
 * de su templo/dungeon, el loot y los colores de cada dios.
 */
public enum GodType {
    ZEUS("zeus", "Griega", 1.1F, 3.4F, 1.9F, 450.0D, 18.0D, 0.30D, ServerBossEvent.BossBarColor.WHITE, "lightning", 100, false, null, 0, 0, List.of(new LootEntry("minecraft:gold_ingot", 8, 16), new LootEntry("minecraft:nether_star", 1, 1)), "rayo_de_zeus", 11.0D, -2.4D, 60, new String[]{"minecraft:quartz_block", "minecraft:quartz_pillar", "minecraft:quartz_bricks", "minecraft:gold_block", "minecraft:glowstone"}, List.of(new LootEntry("minecraft:gold_ingot", 8, 8), new LootEntry("minecraft:golden_apple", 2, 2)), 0xFFD54F, 0xFFFFFF),
    POSEIDON("poseidon", "Griega", 1.1F, 3.4F, 1.9F, 430.0D, 17.0D, 0.30D, ServerBossEvent.BossBarColor.BLUE, "summon_drowned", 220, false, MobEffects.MOVEMENT_SLOWDOWN, 60, 0, List.of(new LootEntry("minecraft:prismarine_shard", 16, 32), new LootEntry("minecraft:heart_of_the_sea", 1, 1)), "tridente_de_poseidon", 10.0D, -2.6D, 80, new String[]{"minecraft:prismarine_bricks", "minecraft:dark_prismarine", "minecraft:prismarine", "minecraft:lapis_block", "minecraft:sea_lantern"}, List.of(new LootEntry("minecraft:prismarine_crystals", 8, 8), new LootEntry("minecraft:nautilus_shell", 2, 2)), 0x01579B, 0x00ACC1),
    HADES("hades", "Griega", 1.1F, 3.4F, 1.9F, 460.0D, 18.0D, 0.29D, ServerBossEvent.BossBarColor.PURPLE, "soul_drain", 120, true, MobEffects.WITHER, 80, 0, List.of(new LootEntry("minecraft:netherite_ingot", 1, 2), new LootEntry("minecraft:wither_skeleton_skull", 1, 1)), "horca_de_hades", 11.0D, -2.4D, 200, new String[]{"minecraft:blackstone", "minecraft:polished_blackstone_bricks", "minecraft:polished_blackstone_bricks", "minecraft:gilded_blackstone", "minecraft:soul_lantern"}, List.of(new LootEntry("minecraft:netherite_scrap", 2, 2), new LootEntry("minecraft:gold_ingot", 8, 8)), 0x212121, 0x7B1FA2),
    ODIN("odin", "Nordica", 1.1F, 3.2F, 1.8F, 440.0D, 17.0D, 0.30D, ServerBossEvent.BossBarColor.BLUE, "spear_volley", 110, false, null, 0, 0, List.of(new LootEntry("minecraft:emerald", 8, 16), new LootEntry("minecraft:enchanted_golden_apple", 1, 1)), "gungnir", 11.0D, -2.6D, 40, new String[]{"minecraft:deepslate_bricks", "minecraft:polished_deepslate", "minecraft:deepslate_tiles", "minecraft:gold_block", "minecraft:lantern"}, List.of(new LootEntry("minecraft:emerald", 8, 8), new LootEntry("minecraft:golden_carrot", 4, 4)), 0x455A64, 0xFFD54F),
    THOR("thor", "Nordica", 1.1F, 3.4F, 1.9F, 470.0D, 20.0D, 0.31D, ServerBossEvent.BossBarColor.RED, "shockwave", 120, false, null, 0, 0, List.of(new LootEntry("minecraft:copper_ingot", 16, 24), new LootEntry("minecraft:nether_star", 1, 1)), "mjolnir", 13.0D, -3.0D, 80, new String[]{"minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "minecraft:mossy_stone_bricks", "minecraft:copper_block", "minecraft:lantern"}, List.of(new LootEntry("minecraft:iron_ingot", 12, 12), new LootEntry("minecraft:golden_apple", 1, 1)), 0xB71C1C, 0x90CAF9),
    LOKI("loki", "Nordica", 1.0F, 3.1F, 1.7F, 380.0D, 15.0D, 0.36D, ServerBossEvent.BossBarColor.GREEN, "teleport_strike", 100, false, MobEffects.POISON, 60, 0, List.of(new LootEntry("minecraft:emerald", 8, 12), new LootEntry("minecraft:phantom_membrane", 4, 8)), "daga_de_loki", 8.0D, -1.8D, 60, new String[]{"minecraft:mossy_cobblestone", "minecraft:spruce_log", "minecraft:cobblestone", "minecraft:emerald_block", "minecraft:soul_lantern"}, List.of(new LootEntry("minecraft:emerald", 8, 8), new LootEntry("minecraft:ender_pearl", 4, 4)), 0x2E7D32, 0xFFD54F),
    RA("ra", "Egipcia", 1.1F, 3.2F, 1.8F, 430.0D, 16.0D, 0.30D, ServerBossEvent.BossBarColor.YELLOW, "fireballs", 90, true, null, 0, 0, List.of(new LootEntry("minecraft:gold_ingot", 16, 24), new LootEntry("minecraft:blaze_rod", 8, 12)), "baculo_de_ra", 9.0D, -2.6D, 30, new String[]{"minecraft:sandstone", "minecraft:chiseled_sandstone", "minecraft:cut_sandstone", "minecraft:gold_block", "minecraft:glowstone"}, List.of(new LootEntry("minecraft:gold_ingot", 12, 12), new LootEntry("minecraft:blaze_powder", 4, 4)), 0xFF8F00, 0xFFD54F),
    ANUBIS("anubis", "Egipcia", 1.1F, 3.2F, 1.8F, 420.0D, 16.0D, 0.32D, ServerBossEvent.BossBarColor.PURPLE, "summon_husks", 220, false, MobEffects.WITHER, 60, 0, List.of(new LootEntry("minecraft:gold_ingot", 8, 16), new LootEntry("minecraft:totem_of_undying", 1, 1)), "guadana_de_anubis", 10.0D, -2.6D, 120, new String[]{"minecraft:sandstone", "minecraft:blackstone", "minecraft:smooth_sandstone", "minecraft:lapis_block", "minecraft:soul_lantern"}, List.of(new LootEntry("minecraft:gold_ingot", 8, 8), new LootEntry("minecraft:lapis_lazuli", 12, 12)), 0x212121, 0xFFD54F),
    QUETZALCOATL("quetzalcoatl", "Mexica", 1.1F, 3.4F, 1.9F, 440.0D, 16.0D, 0.33D, ServerBossEvent.BossBarColor.GREEN, "levitation_wind", 110, false, MobEffects.LEVITATION, 40, 0, List.of(new LootEntry("minecraft:emerald", 12, 20), new LootEntry("minecraft:enchanted_golden_apple", 1, 1)), "pluma_de_quetzalcoatl", 9.0D, -2.2D, 100, new String[]{"minecraft:mossy_stone_bricks", "minecraft:jungle_log", "minecraft:stone_bricks", "minecraft:emerald_block", "minecraft:shroomlight"}, List.of(new LootEntry("minecraft:emerald", 10, 10), new LootEntry("minecraft:golden_apple", 2, 2)), 0x00C853, 0xFFD54F),
    TLALOC("tlaloc", "Mexica", 1.1F, 3.4F, 1.9F, 450.0D, 17.0D, 0.29D, ServerBossEvent.BossBarColor.BLUE, "lightning_rain", 130, false, MobEffects.MOVEMENT_SLOWDOWN, 80, 0, List.of(new LootEntry("minecraft:lapis_lazuli", 16, 24), new LootEntry("minecraft:trident", 1, 1)), "mascara_de_tlaloc", 9.0D, -2.4D, 400, new String[]{"minecraft:dark_prismarine", "minecraft:prismarine_bricks", "minecraft:prismarine", "minecraft:lapis_block", "minecraft:sea_lantern"}, List.of(new LootEntry("minecraft:lapis_lazuli", 16, 16), new LootEntry("minecraft:prismarine_shard", 8, 8)), 0x0288D1, 0x00E5FF),
    AMATERASU("amaterasu", "Japonesa", 1.0F, 3.1F, 1.7F, 410.0D, 15.0D, 0.32D, ServerBossEvent.BossBarColor.PINK, "solar_flare", 110, true, null, 0, 0, List.of(new LootEntry("minecraft:gold_ingot", 12, 20), new LootEntry("minecraft:nether_star", 1, 1)), "espejo_de_amaterasu", 9.0D, -2.4D, 160, new String[]{"minecraft:quartz_block", "minecraft:cherry_log", "minecraft:quartz_bricks", "minecraft:gold_block", "minecraft:ochre_froglight"}, List.of(new LootEntry("minecraft:gold_ingot", 10, 10), new LootEntry("minecraft:golden_carrot", 4, 4)), 0xF8BBD0, 0xC62828),
    SUSANOO("susanoo", "Japonesa", 1.1F, 3.2F, 1.8F, 440.0D, 18.0D, 0.34D, ServerBossEvent.BossBarColor.BLUE, "dash_strike", 100, false, null, 0, 0, List.of(new LootEntry("minecraft:diamond", 4, 8), new LootEntry("minecraft:prismarine_crystals", 8, 16)), "katana_de_susanoo", 11.0D, -2.0D, 60, new String[]{"minecraft:dark_prismarine", "minecraft:warped_stem", "minecraft:prismarine_bricks", "minecraft:lapis_block", "minecraft:verdant_froglight"}, List.of(new LootEntry("minecraft:diamond", 3, 3), new LootEntry("minecraft:prismarine_crystals", 8, 8)), 0x006064, 0x80DEEA),
    ATENEA("atenea", "Griega", 1.1F, 3.2F, 1.8F, 430.0D, 17.0D, 0.31D, ServerBossEvent.BossBarColor.WHITE, "aegis_guard", 300, false, null, 0, 0, List.of(new LootEntry("minecraft:experience_bottle", 8, 16), new LootEntry("minecraft:diamond", 3, 6)), "lanza_de_atenea", 11.0D, -2.4D, 300, new String[]{"minecraft:smooth_quartz", "minecraft:quartz_pillar", "minecraft:quartz_bricks", "minecraft:lapis_block", "minecraft:lantern"}, List.of(new LootEntry("minecraft:emerald", 8, 8), new LootEntry("minecraft:experience_bottle", 8, 8)), 0xECEFF1, 0x1565C0),
    SHIVA("shiva", "Hindu", 1.1F, 3.4F, 1.9F, 480.0D, 19.0D, 0.30D, ServerBossEvent.BossBarColor.BLUE, "third_eye", 110, true, MobEffects.POISON, 60, 1, List.of(new LootEntry("minecraft:nether_star", 1, 1), new LootEntry("minecraft:gold_ingot", 12, 20)), "tridente_de_shiva", 12.0D, -2.6D, 100, new String[]{"minecraft:polished_basalt", "minecraft:basalt", "minecraft:polished_basalt", "minecraft:gold_block", "minecraft:glowstone"}, List.of(new LootEntry("minecraft:gold_ingot", 10, 10), new LootEntry("minecraft:magma_cream", 4, 4)), 0x1565C0, 0xFF6D00),
    HUITZILOPOCHTLI("huitzilopochtli", "Mexica", 1.1F, 3.4F, 1.9F, 460.0D, 19.0D, 0.32D, ServerBossEvent.BossBarColor.RED, "summon_skeletons", 220, true, null, 0, 0, List.of(new LootEntry("minecraft:gold_ingot", 12, 20), new LootEntry("minecraft:emerald", 8, 12)), "macuahuitl_de_huitzilopochtli", 12.0D, -2.8D, 120, new String[]{"minecraft:red_sandstone", "minecraft:chiseled_red_sandstone", "minecraft:cut_red_sandstone", "minecraft:gold_block", "minecraft:glowstone"}, List.of(new LootEntry("minecraft:gold_ingot", 10, 10), new LootEntry("minecraft:emerald", 6, 6)), 0xC62828, 0x00C853);

    private final String id;
    private final String mythology;
    private final ResourceLocation texture;
    private final float width;
    private final float height;
    private final float scale;
    private final double hp;
    private final double damage;
    private final double speed;
    private final ServerBossEvent.BossBarColor barColor;
    private final String ability;
    private final int abilityCooldown;
    private final boolean fireImmune;
    private final MobEffect hitEffect;
    private final int effectDuration;
    private final int effectAmplifier;
    private final List<LootEntry> loot;
    private final String weaponId;
    private final double weaponDamage;
    private final double weaponSpeed;
    private final int weaponCooldown;
    private final String[] palette;
    private final List<LootEntry> chestLoot;
    private final int eggPrimary;
    private final int eggSecondary;

    GodType(String id, String mythology, float width, float height, float scale,
            double hp, double damage, double speed,
            ServerBossEvent.BossBarColor barColor, String ability, int abilityCooldown,
            boolean fireImmune, MobEffect hitEffect, int effectDuration, int effectAmplifier,
            List<LootEntry> loot, String weaponId, double weaponDamage, double weaponSpeed,
            int weaponCooldown, String[] palette, List<LootEntry> chestLoot,
            int eggPrimary, int eggSecondary) {
        this.id = id;
        this.mythology = mythology;
        this.texture = new ResourceLocation(DiosesMitologicos.MODID, "textures/entity/" + id + ".png");
        this.width = width;
        this.height = height;
        this.scale = scale;
        this.hp = hp;
        this.damage = damage;
        this.speed = speed;
        this.barColor = barColor;
        this.ability = ability;
        this.abilityCooldown = abilityCooldown;
        this.fireImmune = fireImmune;
        this.hitEffect = hitEffect;
        this.effectDuration = effectDuration;
        this.effectAmplifier = effectAmplifier;
        this.loot = loot;
        this.weaponId = weaponId;
        this.weaponDamage = weaponDamage;
        this.weaponSpeed = weaponSpeed;
        this.weaponCooldown = weaponCooldown;
        this.palette = palette;
        this.chestLoot = chestLoot;
        this.eggPrimary = eggPrimary;
        this.eggSecondary = eggSecondary;
    }

    public String id() { return id; }
    public String mythology() { return mythology; }
    public ResourceLocation texture() { return texture; }
    public float width() { return width; }
    public float height() { return height; }
    public float scale() { return scale; }
    public double hp() { return hp; }
    public double damage() { return damage; }
    public double speed() { return speed; }
    public ServerBossEvent.BossBarColor barColor() { return barColor; }
    public String ability() { return ability; }
    public int abilityCooldown() { return abilityCooldown; }
    public boolean fireImmune() { return fireImmune; }
    public MobEffect hitEffect() { return hitEffect; }
    public int effectDuration() { return effectDuration; }
    public int effectAmplifier() { return effectAmplifier; }
    public List<LootEntry> loot() { return loot; }
    public String weaponId() { return weaponId; }
    public double weaponDamage() { return weaponDamage; }
    public double weaponSpeed() { return weaponSpeed; }
    public int weaponCooldown() { return weaponCooldown; }
    /** Bloques del templo: piso, pilar, pared, acento y luz. */
    public String[] palette() { return palette; }
    public List<LootEntry> chestLoot() { return chestLoot; }
    public int eggPrimary() { return eggPrimary; }
    public int eggSecondary() { return eggSecondary; }

    private static final Map<String, GodType> BY_ID = new HashMap<>();

    static {
        for (GodType type : values()) {
            BY_ID.put(type.id, type);
        }
    }

    /** Busca el dios que corresponde a un tipo de entidad registrado. */
    public static GodType fromEntityType(EntityType<?> type) {
        ResourceLocation key = ForgeRegistries.ENTITY_TYPES.getKey(type);
        GodType found = key != null ? BY_ID.get(key.getPath()) : null;
        return found != null ? found : ZEUS;
    }

    /** Un botin: item de Minecraft, cantidad minima y maxima. */
    public record LootEntry(String itemId, int min, int max) {
    }
}
