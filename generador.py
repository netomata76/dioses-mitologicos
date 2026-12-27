#!/usr/bin/env python3
"""Generador de codigo para el mod Dioses Mitologicos (Forge 1.20.1).

15 dioses de mitologias de todo el mundo como jefes: cada uno con su
templo/dungeon (se construye al usar su totem), su ataque especial y su
arma legendaria como loot. La tabla GODS es la unica fuente de verdad.

Para regenerar: python3 generador.py
"""
import json
import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
JAVA = os.path.join(ROOT, "src/main/java/com/neto/diosesmitologicos")
ASSETS = os.path.join(ROOT, "src/main/resources/assets/diosesmitologicos")
LANG = os.path.join(ASSETS, "lang")
MODELS = os.path.join(ASSETS, "models/item")
TEX_ENTITY = os.path.join(ASSETS, "textures/entity")
TEX_ITEM = os.path.join(ASSETS, "textures/item")

# Nombre del campo en MobEffects (1.20.1): SLOWNESS no existe, es MOVEMENT_SLOWDOWN.
EFFECT_JAVA = {"SLOWNESS": "MOVEMENT_SLOWDOWN"}

# Cada dios: estadisticas, ataque especial, arma, paleta del templo,
# loot, cofre del templo, colores de huevo/icono y aspecto (skin).
GODS = [
    dict(id="zeus", name_es="Zeus", name_en="Zeus", myth_es="Griega", myth_en="Greek",
         scale=1.9, hp=450, dmg=18, speed=0.30, bar="WHITE",
         ability="lightning", ability_cd=100, fire_immune=False,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("gold_ingot", 8, 16), ("nether_star", 1, 1)],
         weapon="rayo_de_zeus", weapon_es="Rayo de Zeus", weapon_en="Zeus' Lightning Bolt",
         weapon_dmg=11, weapon_speed=-2.4, weapon_cd=60, shape="bolt",
         weapon_desc_es="Clic derecho: cae un rayo donde apuntas",
         weapon_desc_en="Right-click: lightning strikes where you aim",
         ability_es="Invoca 3 rayos sobre ti", ability_en="Calls 3 lightning bolts on you",
         palette=("quartz_block", "quartz_pillar", "quartz_bricks", "gold_block", "glowstone"),
         chest=[("gold_ingot", 8), ("golden_apple", 2)],
         egg=(0xFFD54F, 0xFFFFFF),
         skin=dict(skin=(0xD9, 0xA0, 0x66), hair=(0xF5, 0xF5, 0xF5), robe=(0xF5, 0xF0, 0xE1),
                   robe_dark=(0xD8, 0xCF, 0xB8), accent=(0xFF, 0xC1, 0x07), eye=(0xFF, 0xD5, 0x4F),
                   beard=(0xF5, 0xF5, 0xF5), pants=(0xE8, 0xE0, 0xCC), boots=(0x8D, 0x6E, 0x63))),
    dict(id="poseidon", name_es="Poseidón", name_en="Poseidon", myth_es="Griega", myth_en="Greek",
         scale=1.9, hp=430, dmg=17, speed=0.30, bar="BLUE",
         ability="summon_drowned", ability_cd=220, fire_immune=False,
         hit_effect="SLOWNESS", eff_dur=60, eff_amp=0,
         loot=[("prismarine_shard", 16, 32), ("heart_of_the_sea", 1, 1)],
         weapon="tridente_de_poseidon", weapon_es="Tridente de Poseidón", weapon_en="Poseidon's Trident",
         weapon_dmg=10, weapon_speed=-2.6, weapon_cd=80, shape="trident",
         weapon_desc_es="Clic derecho: ola que empuja a los enemigos cercanos",
         weapon_desc_en="Right-click: wave that pushes nearby enemies",
         ability_es="Invoca ahogados que pelean por él", ability_en="Summons drowned to fight for him",
         palette=("prismarine_bricks", "dark_prismarine", "prismarine", "lapis_block", "sea_lantern"),
         chest=[("prismarine_crystals", 8), ("nautilus_shell", 2)],
         egg=(0x01579B, 0x00ACC1),
         skin=dict(skin=(0xC6, 0x8B, 0x59), hair=(0x26, 0x3B, 0x4A), robe=(0x00, 0x69, 0x7A),
                   robe_dark=(0x00, 0x4D, 0x5C), accent=(0x4D, 0xD0, 0xE1), eye=(0x00, 0xE5, 0xFF),
                   beard=(0x26, 0x3B, 0x4A), pants=(0x00, 0x4D, 0x5C), boots=(0x26, 0x3B, 0x4A))),
    dict(id="hades", name_es="Hades", name_en="Hades", myth_es="Griega", myth_en="Greek",
         scale=1.9, hp=460, dmg=18, speed=0.29, bar="PURPLE",
         ability="soul_drain", ability_cd=120, fire_immune=True,
         hit_effect="WITHER", eff_dur=80, eff_amp=0,
         loot=[("netherite_ingot", 1, 2), ("wither_skeleton_skull", 1, 1)],
         weapon="horca_de_hades", weapon_es="Horca de Hades", weapon_en="Hades' Bident",
         weapon_dmg=11, weapon_speed=-2.4, weapon_cd=200, shape="fork",
         weapon_desc_es="Golpea con Wither. Clic derecho: invisibilidad y velocidad",
         weapon_desc_en="Hits apply Wither. Right-click: invisibility and speed",
         ability_es="Te drena la vida y se cura con ella", ability_en="Drains your health and heals himself",
         palette=("blackstone", "polished_blackstone_bricks", "polished_blackstone_bricks",
                  "gilded_blackstone", "soul_lantern"),
         chest=[("netherite_scrap", 2), ("gold_ingot", 8)],
         egg=(0x212121, 0x7B1FA2),
         skin=dict(skin=(0xE0, 0xD6, 0xC8), hair=(0x1A, 0x1A, 0x1A), robe=(0x21, 0x21, 0x21),
                   robe_dark=(0x12, 0x12, 0x12), accent=(0x9C, 0x27, 0xB0), eye=(0xE0, 0x40, 0xFB),
                   beard=(0x1A, 0x1A, 0x1A), pants=(0x12, 0x12, 0x12), boots=(0x00, 0x00, 0x00))),
    dict(id="odin", name_es="Odín", name_en="Odin", myth_es="Nórdica", myth_en="Norse",
         scale=1.8, hp=440, dmg=17, speed=0.30, bar="BLUE",
         ability="spear_volley", ability_cd=110, fire_immune=False,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("emerald", 8, 16), ("enchanted_golden_apple", 1, 1)],
         weapon="gungnir", weapon_es="Gungnir, lanza de Odín", weapon_en="Gungnir, Odin's Spear",
         weapon_dmg=11, weapon_speed=-2.6, weapon_cd=40, shape="spear",
         weapon_desc_es="Clic derecho: lanza una jabalina que nunca falla el rumbo",
         weapon_desc_en="Right-click: throws a spear straight ahead",
         ability_es="Lanza 3 jabalinas contra ti", ability_en="Throws 3 spears at you",
         palette=("deepslate_bricks", "polished_deepslate", "deepslate_tiles", "gold_block", "lantern"),
         chest=[("emerald", 8), ("golden_carrot", 4)],
         egg=(0x455A64, 0xFFD54F),
         skin=dict(skin=(0xD9, 0xA0, 0x66), hair=(0x9E, 0x9E, 0x9E), robe=(0x37, 0x47, 0x4F),
                   robe_dark=(0x26, 0x32, 0x38), accent=(0xFF, 0xC1, 0x07), eye=(0x40, 0xC4, 0xFF),
                   beard=(0x9E, 0x9E, 0x9E), pants=(0x26, 0x32, 0x38), boots=(0x4E, 0x34, 0x2E),
                   eye_patch=True)),
    dict(id="thor", name_es="Thor", name_en="Thor", myth_es="Nórdica", myth_en="Norse",
         scale=1.9, hp=470, dmg=20, speed=0.31, bar="RED",
         ability="shockwave", ability_cd=120, fire_immune=False,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("copper_ingot", 16, 24), ("nether_star", 1, 1)],
         weapon="mjolnir", weapon_es="Mjolnir, martillo de Thor", weapon_en="Mjolnir, Thor's Hammer",
         weapon_dmg=13, weapon_speed=-3.0, weapon_cd=80, shape="hammer",
         weapon_desc_es="Clic derecho: cae un rayo donde apuntas",
         weapon_desc_en="Right-click: lightning strikes where you aim",
         ability_es="Onda de choque con rayos si te acercas", ability_en="Lightning shockwave if you get close",
         palette=("stone_bricks", "chiseled_stone_bricks", "mossy_stone_bricks", "copper_block", "lantern"),
         chest=[("iron_ingot", 12), ("golden_apple", 1)],
         egg=(0xB71C1C, 0x90CAF9),
         skin=dict(skin=(0xE8, 0xB0, 0x7A), hair=(0xD8, 0x43, 0x15), robe=(0x78, 0x90, 0x9C),
                   robe_dark=(0x54, 0x6E, 0x7A), accent=(0xC6, 0x28, 0x28), eye=(0x40, 0xC4, 0xFF),
                   beard=(0xD8, 0x43, 0x15), pants=(0x37, 0x47, 0x4F), boots=(0x4E, 0x34, 0x2E),
                   cape=(0xB7, 0x1C, 0x1C))),
    dict(id="loki", name_es="Loki", name_en="Loki", myth_es="Nórdica", myth_en="Norse",
         scale=1.7, hp=380, dmg=15, speed=0.36, bar="GREEN",
         ability="teleport_strike", ability_cd=100, fire_immune=False,
         hit_effect="POISON", eff_dur=60, eff_amp=0,
         loot=[("emerald", 8, 12), ("phantom_membrane", 4, 8)],
         weapon="daga_de_loki", weapon_es="Daga de Loki", weapon_en="Loki's Dagger",
         weapon_dmg=8, weapon_speed=-1.8, weapon_cd=60, shape="dagger",
         weapon_desc_es="Golpea con veneno. Clic derecho: te teletransporta hacia adelante",
         weapon_desc_en="Hits apply poison. Right-click: teleport forward",
         ability_es="Se teletransporta detrás de ti y te ciega",
         ability_en="Teleports behind you and blinds you",
         palette=("mossy_cobblestone", "spruce_log", "cobblestone", "emerald_block", "soul_lantern"),
         chest=[("emerald", 8), ("ender_pearl", 4)],
         egg=(0x2E7D32, 0xFFD54F),
         skin=dict(skin=(0xF0, 0xD6, 0xB8), hair=(0x1A, 0x1A, 0x1A), robe=(0x1B, 0x5E, 0x20),
                   robe_dark=(0x12, 0x3D, 0x16), accent=(0xFF, 0xC1, 0x07), eye=(0x69, 0xF0, 0xAE),
                   beard=None, pants=(0x12, 0x3D, 0x16), boots=(0x1A, 0x1A, 0x1A))),
    dict(id="ra", name_es="Ra", name_en="Ra", myth_es="Egipcia", myth_en="Egyptian",
         scale=1.8, hp=430, dmg=16, speed=0.30, bar="YELLOW",
         ability="fireballs", ability_cd=90, fire_immune=True,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("gold_ingot", 16, 24), ("blaze_rod", 8, 12)],
         weapon="baculo_de_ra", weapon_es="Báculo de Ra", weapon_en="Ra's Staff",
         weapon_dmg=9, weapon_speed=-2.6, weapon_cd=30, shape="staff",
         weapon_desc_es="Clic derecho: dispara una bola de fuego",
         weapon_desc_en="Right-click: shoot a fireball",
         ability_es="Dispara bolas de fuego del sol", ability_en="Shoots solar fireballs",
         palette=("sandstone", "chiseled_sandstone", "cut_sandstone", "gold_block", "glowstone"),
         chest=[("gold_ingot", 12), ("blaze_powder", 4)],
         egg=(0xFF8F00, 0xFFD54F),
         skin=dict(skin=(0x8D, 0x55, 0x2E), hair=(0x1A, 0x1A, 0x1A), robe=(0xFF, 0xA0, 0x00),
                   robe_dark=(0xE6, 0x51, 0x00), accent=(0xFF, 0xD5, 0x4F), eye=(0xFF, 0x6D, 0x00),
                   beard=None, pants=(0xE6, 0x51, 0x00), boots=(0x5D, 0x40, 0x37),
                   hat_band=(0xFF, 0xC1, 0x07), sun_disc=True)),
    dict(id="anubis", name_es="Anubis", name_en="Anubis", myth_es="Egipcia", myth_en="Egyptian",
         scale=1.8, hp=420, dmg=16, speed=0.32, bar="PURPLE",
         ability="summon_husks", ability_cd=220, fire_immune=False,
         hit_effect="WITHER", eff_dur=60, eff_amp=0,
         loot=[("gold_ingot", 8, 16), ("totem_of_undying", 1, 1)],
         weapon="guadana_de_anubis", weapon_es="Guadaña de Anubis", weapon_en="Anubis' Scythe",
         weapon_dmg=10, weapon_speed=-2.6, weapon_cd=120, shape="scythe",
         weapon_desc_es="Robas vida al golpear. Clic derecho: Wither a enemigos cercanos",
         weapon_desc_en="Steal health on hit. Right-click: Wither nearby enemies",
         ability_es="Invoca momias (husks) y roba vida al golpear",
         ability_en="Summons husks and steals health on hit",
         palette=("sandstone", "blackstone", "smooth_sandstone", "lapis_block", "soul_lantern"),
         chest=[("gold_ingot", 8), ("lapis_lazuli", 12)],
         egg=(0x212121, 0xFFD54F),
         skin=dict(skin=(0x21, 0x21, 0x21), hair=(0x00, 0x00, 0x00), robe=(0x37, 0x47, 0x4F),
                   robe_dark=(0x26, 0x32, 0x38), accent=(0xFF, 0xC1, 0x07), eye=(0xFF, 0xD5, 0x4F),
                   beard=None, pants=(0x26, 0x32, 0x38), boots=(0x00, 0x00, 0x00),
                   hat_band=(0xFF, 0xC1, 0x07), ears=True)),
    dict(id="quetzalcoatl", name_es="Quetzalcóatl", name_en="Quetzalcoatl", myth_es="Mexica",
         myth_en="Mexica",
         scale=1.9, hp=440, dmg=16, speed=0.33, bar="GREEN",
         ability="levitation_wind", ability_cd=110, fire_immune=False,
         hit_effect="LEVITATION", eff_dur=40, eff_amp=0,
         loot=[("emerald", 12, 20), ("enchanted_golden_apple", 1, 1)],
         weapon="pluma_de_quetzalcoatl", weapon_es="Pluma de Quetzalcóatl",
         weapon_en="Quetzalcoatl's Feather",
         weapon_dmg=9, weapon_speed=-2.2, weapon_cd=100, shape="feather",
         weapon_desc_es="Clic derecho: te lanza al aire con caída lenta",
         weapon_desc_en="Right-click: launch into the air with slow falling",
         ability_es="Viento que te levanta y te empuja", ability_en="Wind that lifts and pushes you",
         palette=("mossy_stone_bricks", "jungle_log", "stone_bricks", "emerald_block", "shroomlight"),
         chest=[("emerald", 10), ("golden_apple", 2)],
         egg=(0x00C853, 0xFFD54F),
         skin=dict(skin=(0xA8, 0x6A, 0x42), hair=(0x00, 0x8A, 0x4C), robe=(0x00, 0x96, 0x88),
                   robe_dark=(0x00, 0x69, 0x5C), accent=(0xFF, 0xC1, 0x07), eye=(0x69, 0xF0, 0xAE),
                   beard=None, pants=(0x00, 0x69, 0x5C), boots=(0x4E, 0x34, 0x2E),
                   hat_band=(0x00, 0xC8, 0x53))),
    dict(id="tlaloc", name_es="Tláloc", name_en="Tlaloc", myth_es="Mexica", myth_en="Mexica",
         scale=1.9, hp=450, dmg=17, speed=0.29, bar="BLUE",
         ability="lightning_rain", ability_cd=130, fire_immune=False,
         hit_effect="SLOWNESS", eff_dur=80, eff_amp=0,
         loot=[("lapis_lazuli", 16, 24), ("trident", 1, 1)],
         weapon="mascara_de_tlaloc", weapon_es="Máscara de Tláloc", weapon_en="Tlaloc's Mask",
         weapon_dmg=9, weapon_speed=-2.4, weapon_cd=400, shape="mask",
         weapon_desc_es="Clic derecho: desata una tormenta con rayos a tu alrededor",
         weapon_desc_en="Right-click: unleash a thunderstorm around you",
         ability_es="Lluvia de rayos alrededor de ti", ability_en="Lightning rain around you",
         palette=("dark_prismarine", "prismarine_bricks", "prismarine", "lapis_block", "sea_lantern"),
         chest=[("lapis_lazuli", 16), ("prismarine_shard", 8)],
         egg=(0x0288D1, 0x00E5FF),
         skin=dict(skin=(0xA8, 0x6A, 0x42), hair=(0x1A, 0x1A, 0x1A), robe=(0x02, 0x77, 0xBD),
                   robe_dark=(0x01, 0x57, 0x9B), accent=(0x00, 0xE5, 0xFF), eye=(0xFF, 0xFF, 0xFF),
                   beard=None, pants=(0x01, 0x57, 0x9B), boots=(0x26, 0x3B, 0x4A),
                   goggles=True)),
    dict(id="amaterasu", name_es="Amaterasu", name_en="Amaterasu", myth_es="Japonesa",
         myth_en="Japanese",
         scale=1.7, hp=410, dmg=15, speed=0.32, bar="PINK",
         ability="solar_flare", ability_cd=110, fire_immune=True,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("gold_ingot", 12, 20), ("nether_star", 1, 1)],
         weapon="espejo_de_amaterasu", weapon_es="Espejo de Amaterasu",
         weapon_en="Amaterasu's Mirror",
         weapon_dmg=9, weapon_speed=-2.4, weapon_cd=160, shape="mirror",
         weapon_desc_es="Clic derecho: ciega y quema a los monstruos cercanos",
         weapon_desc_en="Right-click: blind and burn nearby monsters",
         ability_es="Destello solar que ciega y quema", ability_en="Solar flare that blinds and burns",
         palette=("quartz_block", "cherry_log", "quartz_bricks", "gold_block", "ochre_froglight"),
         chest=[("gold_ingot", 10), ("golden_carrot", 4)],
         egg=(0xF8BBD0, 0xC62828),
         skin=dict(skin=(0xF5, 0xD7, 0xB0), hair=(0x1A, 0x1A, 0x1A), robe=(0xFA, 0xFA, 0xFA),
                   robe_dark=(0xC6, 0x28, 0x28), accent=(0xC6, 0x28, 0x28), eye=(0xD5, 0x00, 0x00),
                   beard=None, pants=(0xC6, 0x28, 0x28), boots=(0x5D, 0x40, 0x37),
                   hat_band=(0xC6, 0x28, 0x28))),
    dict(id="susanoo", name_es="Susanoo", name_en="Susanoo", myth_es="Japonesa", myth_en="Japanese",
         scale=1.8, hp=440, dmg=18, speed=0.34, bar="BLUE",
         ability="dash_strike", ability_cd=100, fire_immune=False,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("diamond", 4, 8), ("prismarine_crystals", 8, 16)],
         weapon="katana_de_susanoo", weapon_es="Katana de Susanoo", weapon_en="Susanoo's Katana",
         weapon_dmg=11, weapon_speed=-2.0, weapon_cd=60, shape="katana",
         weapon_desc_es="Clic derecho: embestida rápida hacia adelante",
         weapon_desc_en="Right-click: dash forward",
         ability_es="Se lanza contra ti con un rayo", ability_en="Dashes at you with lightning",
         palette=("dark_prismarine", "warped_stem", "prismarine_bricks", "lapis_block",
                  "verdant_froglight"),
         chest=[("diamond", 3), ("prismarine_crystals", 8)],
         egg=(0x006064, 0x80DEEA),
         skin=dict(skin=(0xE8, 0xB0, 0x7A), hair=(0x26, 0x3B, 0x4A), robe=(0x00, 0x60, 0x64),
                   robe_dark=(0x00, 0x4D, 0x40), accent=(0x80, 0xDE, 0xEA), eye=(0x18, 0xFF, 0xFF),
                   beard=None, pants=(0x00, 0x4D, 0x40), boots=(0x26, 0x3B, 0x4A))),
    dict(id="atenea", name_es="Atenea", name_en="Athena", myth_es="Griega", myth_en="Greek",
         scale=1.8, hp=430, dmg=17, speed=0.31, bar="WHITE",
         ability="aegis_guard", ability_cd=300, fire_immune=False,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("experience_bottle", 8, 16), ("diamond", 3, 6)],
         weapon="lanza_de_atenea", weapon_es="Lanza de Atenea", weapon_en="Athena's Spear",
         weapon_dmg=11, weapon_speed=-2.4, weapon_cd=300, shape="spear",
         weapon_desc_es="Clic derecho: escudo de la Égida (resistencia y corazones extra)",
         weapon_desc_en="Right-click: Aegis shield (resistance and extra hearts)",
         ability_es="Escudo de la Égida: se vuelve casi invulnerable por unos segundos",
         ability_en="Aegis shield: nearly invulnerable for a few seconds",
         palette=("smooth_quartz", "quartz_pillar", "quartz_bricks", "lapis_block", "lantern"),
         chest=[("emerald", 8), ("experience_bottle", 8)],
         egg=(0xECEFF1, 0x1565C0),
         skin=dict(skin=(0xE8, 0xB0, 0x7A), hair=(0x3E, 0x27, 0x23), robe=(0xB0, 0x8D, 0x57),
                   robe_dark=(0x8D, 0x6E, 0x3F), accent=(0xFF, 0xC1, 0x07), eye=(0x90, 0xA4, 0xAE),
                   beard=None, pants=(0x1A, 0x23, 0x7E), boots=(0x8D, 0x6E, 0x3F),
                   hat_band=(0xFF, 0xC1, 0x07), cape=(0x15, 0x65, 0xC0))),
    dict(id="shiva", name_es="Shiva", name_en="Shiva", myth_es="Hindú", myth_en="Hindu",
         scale=1.9, hp=480, dmg=19, speed=0.30, bar="BLUE",
         ability="third_eye", ability_cd=110, fire_immune=True,
         hit_effect="POISON", eff_dur=60, eff_amp=1,
         loot=[("nether_star", 1, 1), ("gold_ingot", 12, 20)],
         weapon="tridente_de_shiva", weapon_es="Tridente de Shiva", weapon_en="Shiva's Trident",
         weapon_dmg=12, weapon_speed=-2.6, weapon_cd=100, shape="trident",
         weapon_desc_es="Clic derecho: rayo de fuego del tercer ojo hacia adelante",
         weapon_desc_en="Right-click: third-eye fire beam forward",
         ability_es="Rayo del tercer ojo que quema y empuja",
         ability_en="Third-eye beam that burns and pushes",
         palette=("polished_basalt", "basalt", "polished_basalt", "gold_block", "glowstone"),
         chest=[("gold_ingot", 10), ("magma_cream", 4)],
         egg=(0x1565C0, 0xFF6D00),
         skin=dict(skin=(0x42, 0x6E, 0xB8), hair=(0x1A, 0x1A, 0x1A), robe=(0x37, 0x47, 0x4F),
                   robe_dark=(0x26, 0x32, 0x38), accent=(0xFF, 0x6D, 0x00), eye=(0xFF, 0x91, 0x00),
                   beard=None, pants=(0x26, 0x32, 0x38), boots=(0x1A, 0x1A, 0x1A),
                   hat_band=(0xFF, 0x6D, 0x00))),
    dict(id="huitzilopochtli", name_es="Huitzilopochtli", name_en="Huitzilopochtli",
         myth_es="Mexica", myth_en="Mexica",
         scale=1.9, hp=460, dmg=19, speed=0.32, bar="RED",
         ability="summon_skeletons", ability_cd=220, fire_immune=True,
         hit_effect="NONE", eff_dur=0, eff_amp=0,
         loot=[("gold_ingot", 12, 20), ("emerald", 8, 12)],
         weapon="macuahuitl_de_huitzilopochtli", weapon_es="Macuahuitl de Huitzilopochtli",
         weapon_en="Huitzilopochtli's Macuahuitl",
         weapon_dmg=12, weapon_speed=-2.8, weapon_cd=120, shape="macuahuitl",
         weapon_desc_es="Clic derecho: ola de fuego que quema y empuja enemigos cercanos",
         weapon_desc_en="Right-click: fire wave that burns and pushes nearby enemies",
         ability_es="Invoca guerreros del sol (esqueletos)",
         ability_en="Summons sun warriors (skeletons)",
         palette=("red_sandstone", "chiseled_red_sandstone", "cut_red_sandstone",
                  "gold_block", "glowstone"),
         chest=[("gold_ingot", 10), ("emerald", 6)],
         egg=(0xC62828, 0x00C853),
         skin=dict(skin=(0xA8, 0x6A, 0x42), hair=(0x1A, 0x1A, 0x1A), robe=(0xC6, 0x28, 0x28),
                   robe_dark=(0x8E, 0x00, 0x00), accent=(0x00, 0x96, 0x88), eye=(0x1A, 0x1A, 0x1A),
                   beard=None, pants=(0x8E, 0x00, 0x00), boots=(0x4E, 0x34, 0x2E),
                   hat_band=(0x00, 0x96, 0x88))),
]

assert len(GODS) == 15, f"Se esperaban 12 dioses, hay {len(GODS)}"
assert len({g["id"] for g in GODS}) == 15, "IDs de dios duplicados"
assert len({g["weapon"] for g in GODS}) == 15, "Armas duplicadas"


def const_name(god_id):
    return god_id.upper()


def dims(scale):
    return round(0.6 * scale, 1), round(1.8 * scale, 1)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("escrito:", path)


def gen_enum():
    entries = []
    for g in GODS:
        w, h = dims(g["scale"])
        eff = g["hit_effect"]
        eff_java = "null" if eff == "NONE" else "MobEffects." + EFFECT_JAVA.get(eff, eff)
        loot_java = ", ".join(
            'new LootEntry("minecraft:%s", %d, %d)' % (item, mn, mx)
            for item, mn, mx in g["loot"])
        chest_java = ", ".join(
            'new LootEntry("minecraft:%s", %d, %d)' % (item, n, n)
            for item, n in g["chest"])
        pal = ", ".join('"minecraft:%s"' % b for b in g["palette"])
        entries.append(
            '    %s("%s", "%s", %.1fF, %.1fF, %.1fF, %d.0D, %d.0D, %.2fD, '
            "ServerBossEvent.BossBarColor.%s, \"%s\", %d, %s, %s, %d, %d, "
            'List.of(%s), "%s", %.1fD, %.1fD, %d, new String[]{%s}, List.of(%s), 0x%06X, 0x%06X)'
            % (const_name(g["id"]), g["id"], g["myth_es"].replace("ó", "o").replace("ú", "u"), w, h, g["scale"], g["hp"],
               g["dmg"], g["speed"], g["bar"], g["ability"], g["ability_cd"],
               "true" if g["fire_immune"] else "false", eff_java, g["eff_dur"],
               g["eff_amp"], loot_java, g["weapon"], g["weapon_dmg"], g["weapon_speed"],
               g["weapon_cd"], pal, chest_java, g["egg"][0], g["egg"][1]))
    body = ",\n".join(entries) + ";\n"
    return """package com.neto.diosesmitologicos;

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
""" + body + """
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
"""


def gen_main():
    return """package com.neto.diosesmitologicos;

import com.mojang.logging.LogUtils;
import com.neto.diosesmitologicos.entity.GodBossEntity;
import java.util.Map;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.entity.EntityAttributeCreationEvent;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import net.minecraftforge.registries.RegistryObject;
import org.slf4j.Logger;

@Mod(DiosesMitologicos.MODID)
public class DiosesMitologicos {
    public static final String MODID = "diosesmitologicos";
    private static final Logger LOGGER = LogUtils.getLogger();

    public DiosesMitologicos() {
        IEventBus modEventBus = FMLJavaModLoadingContext.get().getModEventBus();

        ModEntities.ENTITY_TYPES.register(modEventBus);
        ModItems.ITEMS.register(modEventBus);
        ModCreativeTab.TABS.register(modEventBus);

        modEventBus.addListener(this::registerAttributes);

        MinecraftForge.EVENT_BUS.register(this);
        LOGGER.info("Dioses Mitologicos cargado: {} dioses jefes.", GodType.values().length);
    }

    private void registerAttributes(EntityAttributeCreationEvent event) {
        for (Map.Entry<GodType, RegistryObject<EntityType<GodBossEntity>>> entry : ModEntities.GODS.entrySet()) {
            event.put(entry.getValue().get(), GodBossEntity.createAttributes(entry.getKey()).build());
        }
    }
}
"""


def gen_entities():
    return """package com.neto.diosesmitologicos;

import com.neto.diosesmitologicos.entity.GodBossEntity;
import java.util.EnumMap;
import java.util.Map;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModEntities {
    public static final DeferredRegister<EntityType<?>> ENTITY_TYPES =
            DeferredRegister.create(ForgeRegistries.ENTITY_TYPES, DiosesMitologicos.MODID);

    /** Un tipo de entidad por dios, registrado desde la tabla GodType. */
    public static final Map<GodType, RegistryObject<EntityType<GodBossEntity>>> GODS =
            new EnumMap<>(GodType.class);

    static {
        for (GodType type : GodType.values()) {
            EntityType.Builder<GodBossEntity> builder = EntityType.Builder
                    .of(GodBossEntity::new, MobCategory.MONSTER)
                    .sized(type.width(), type.height())
                    .clientTrackingRange(10);
            if (type.fireImmune()) {
                builder.fireImmune();
            }
            GODS.put(type, ENTITY_TYPES.register(type.id(), () -> builder.build(type.id())));
        }
    }
}
"""


def gen_items():
    return """package com.neto.diosesmitologicos;

import com.neto.diosesmitologicos.item.GodTotemItem;
import com.neto.diosesmitologicos.item.GodWeaponItem;
import java.util.EnumMap;
import java.util.Map;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Rarity;
import net.minecraftforge.common.ForgeSpawnEggItem;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModItems {
    public static final DeferredRegister<Item> ITEMS =
            DeferredRegister.create(ForgeRegistries.ITEMS, DiosesMitologicos.MODID);

    /** Un huevo de aparicion por dios. */
    public static final Map<GodType, RegistryObject<Item>> SPAWN_EGGS =
            new EnumMap<>(GodType.class);
    /** Un totem por dios: construye su templo/dungeon y lo invoca. */
    public static final Map<GodType, RegistryObject<Item>> TOTEMS =
            new EnumMap<>(GodType.class);
    /** El arma legendaria de cada dios (su loot principal). */
    public static final Map<GodType, RegistryObject<Item>> WEAPONS =
            new EnumMap<>(GodType.class);

    static {
        for (GodType type : GodType.values()) {
            SPAWN_EGGS.put(type, ITEMS.register(type.id() + "_spawn_egg",
                    () -> new ForgeSpawnEggItem(ModEntities.GODS.get(type),
                            type.eggPrimary(), type.eggSecondary(), new Item.Properties())));
            TOTEMS.put(type, ITEMS.register(type.id() + "_totem",
                    () -> new GodTotemItem(type, new Item.Properties().stacksTo(1).rarity(Rarity.EPIC))));
            WEAPONS.put(type, ITEMS.register(type.weaponId(),
                    () -> new GodWeaponItem(type, new Item.Properties().stacksTo(1).rarity(Rarity.EPIC))));
        }
    }
}
"""


def gen_tab():
    return """package com.neto.diosesmitologicos;

import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.RegistryObject;

public class ModCreativeTab {
    public static final DeferredRegister<CreativeModeTab> TABS =
            DeferredRegister.create(Registries.CREATIVE_MODE_TAB, DiosesMitologicos.MODID);

    public static final RegistryObject<CreativeModeTab> GOD_TAB = TABS.register("god_tab",
            () -> CreativeModeTab.builder()
                    .withTabsBefore(CreativeModeTabs.SPAWN_EGGS)
                    .icon(() -> ModItems.TOTEMS.get(GodType.ZEUS).get().getDefaultInstance())
                    .title(Component.translatable("itemGroup.diosesmitologicos.god_tab"))
                    .displayItems((parameters, output) -> {
                        for (GodType type : GodType.values()) {
                            output.accept(ModItems.TOTEMS.get(type).get());
                        }
                        for (GodType type : GodType.values()) {
                            output.accept(ModItems.WEAPONS.get(type).get());
                        }
                        for (GodType type : GodType.values()) {
                            output.accept(ModItems.SPAWN_EGGS.get(type).get());
                        }
                    }).build());
}
"""


def gen_entity():
    return """package com.neto.diosesmitologicos.entity;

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
"""


def gen_temple():
    return """package com.neto.diosesmitologicos;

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
"""


def gen_totem():
    return """package com.neto.diosesmitologicos.item;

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
"""


def gen_weapon():
    return """package com.neto.diosesmitologicos.item;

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
"""


def gen_client_setup():
    return """package com.neto.diosesmitologicos.client;

import com.neto.diosesmitologicos.DiosesMitologicos;
import com.neto.diosesmitologicos.GodType;
import com.neto.diosesmitologicos.ModEntities;
import net.minecraft.client.renderer.entity.EntityRenderers;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLClientSetupEvent;

@Mod.EventBusSubscriber(modid = DiosesMitologicos.MODID, bus = Mod.EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientSetup {
    @SubscribeEvent
    public static void onClientSetup(FMLClientSetupEvent event) {
        for (GodType type : GodType.values()) {
            EntityRenderers.register(ModEntities.GODS.get(type).get(), GodBossRenderer::new);
        }
    }
}
"""


def gen_renderer():
    return """package com.neto.diosesmitologicos.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.neto.diosesmitologicos.entity.GodBossEntity;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;

/**
 * Todos los dioses usan modelo humanoide con su propia skin (textura 64x64
 * generada para cada dios) y su escala de gigante.
 */
public class GodBossRenderer extends MobRenderer<GodBossEntity, HumanoidModel<GodBossEntity>> {
    public GodBossRenderer(EntityRendererProvider.Context context) {
        super(context, new HumanoidModel<>(context.bakeLayer(ModelLayers.PLAYER)), 0.7F);
    }

    @Override
    public ResourceLocation getTextureLocation(GodBossEntity entity) {
        return entity.getGodType().texture();
    }

    @Override
    protected void scale(GodBossEntity entity, PoseStack pose, float partialTick) {
        float s = entity.getGodType().scale();
        pose.scale(s, s, s);
    }
}
"""


def gen_lang(es):
    data = {}
    for g in GODS:
        name = g["name_es"] if es else g["name_en"]
        data["entity.diosesmitologicos." + g["id"]] = name
        if es:
            data["item.diosesmitologicos." + g["id"] + "_spawn_egg"] = "Huevo generador de " + name
            data["item.diosesmitologicos." + g["id"] + "_totem"] = "Tótem de " + name
            data["item.diosesmitologicos." + g["weapon"]] = g["weapon_es"]
            data["item.diosesmitologicos." + g["weapon"] + ".desc"] = g["weapon_desc_es"]
        else:
            data["item.diosesmitologicos." + g["id"] + "_spawn_egg"] = name + " Spawn Egg"
            data["item.diosesmitologicos." + g["id"] + "_totem"] = name + " Totem"
            data["item.diosesmitologicos." + g["weapon"]] = g["weapon_en"]
            data["item.diosesmitologicos." + g["weapon"] + ".desc"] = g["weapon_desc_en"]
    if es:
        data["item.diosesmitologicos.god_totem.desc"] = (
            "Úsalo en el suelo: construye el templo/dungeon del dios frente a ti y lo invoca")
        data["item.diosesmitologicos.god_totem.warn"] = (
            "¡Ojo! Reemplaza los bloques del área. Úsalo en un lugar plano y abierto")
        data["message.diosesmitologicos.temple"] = "El templo de %s ha aparecido. ¡Prepárate!"
    else:
        data["item.diosesmitologicos.god_totem.desc"] = (
            "Use on the ground: builds the god's temple/dungeon in front of you and summons him")
        data["item.diosesmitologicos.god_totem.warn"] = (
            "Warning! It replaces blocks in the area. Use in a flat, open place")
        data["message.diosesmitologicos.temple"] = "The temple of %s has appeared. Get ready!"
    data["itemGroup.diosesmitologicos.god_tab"] = "Dioses Mitológicos" if es else "Mythological Gods"
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def gen_models():
    for g in GODS:
        write(os.path.join(MODELS, g["id"] + "_spawn_egg.json"),
              json.dumps({"parent": "item/template_spawn_egg"}, indent=2) + "\n")
        write(os.path.join(MODELS, g["id"] + "_totem.json"),
              json.dumps({"parent": "item/generated",
                          "textures": {"layer0": "diosesmitologicos:item/" + g["id"] + "_totem"}},
                         indent=2) + "\n")
        write(os.path.join(MODELS, g["weapon"] + ".json"),
              json.dumps({"parent": "item/handheld",
                          "textures": {"layer0": "diosesmitologicos:item/" + g["weapon"]}},
                         indent=2) + "\n")


def _box(draw, x, y, w, h, color):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=color + (255,))


def _px(draw, x, y, color):
    draw.point((x, y), fill=color + (255,))


def _shade(color, factor):
    return tuple(max(0, min(255, int(c * factor))) for c in color)


def gen_skin(g):
    """Skin humanoide 64x64 para el dios, dibujada con su paleta."""
    s = g["skin"]
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    skin, hair, robe = s["skin"], s["hair"], s["robe"]
    robe_dark, accent, eye = s["robe_dark"], s["accent"], s["eye"]

    # Cabeza (region 0,0 - 32,16)
    _box(d, 0, 0, 32, 16, skin)
    _box(d, 8, 0, 8, 8, hair)            # parte superior
    _box(d, 24, 8, 8, 8, hair)           # atras (pelo largo)
    side_hair = 8 if g["id"] in ("amaterasu", "atenea") else 4
    _box(d, 0, 8, 8, side_hair, hair)    # lado derecho
    _box(d, 16, 8, 8, side_hair, hair)   # lado izquierdo
    _box(d, 8, 8, 8, 2, hair)            # flequillo frontal
    if s.get("goggles"):
        _box(d, 8, 11, 3, 3, (0xFF, 0xFF, 0xFF))
        _box(d, 13, 11, 3, 3, (0xFF, 0xFF, 0xFF))
        _px(d, 9, 12, (0x01, 0x57, 0x9B))
        _px(d, 14, 12, (0x01, 0x57, 0x9B))
        _px(d, 10, 14, (0xFF, 0xFF, 0xFF))   # colmillos de Tlaloc
        _px(d, 13, 14, (0xFF, 0xFF, 0xFF))
    else:
        _box(d, 9, 12, 2, 1, eye)
        _box(d, 13, 12, 2, 1, eye)
        if s.get("eye_patch"):
            _box(d, 13, 12, 2, 1, (0x1A, 0x1A, 0x1A))   # parche de Odin
            _px(d, 12, 11, (0x1A, 0x1A, 0x1A))
            _px(d, 15, 13, (0x1A, 0x1A, 0x1A))
    if g["id"] == "shiva":
        _box(d, 11, 10, 2, 1, (0xFF, 0x3D, 0x00))   # tercer ojo en la frente
    if s.get("beard"):
        _box(d, 8, 13, 8, 3, s["beard"])
        _box(d, 0, 12, 8, 4, s["beard"])
        _box(d, 16, 12, 8, 4, s["beard"])
        _box(d, 11, 14, 2, 1, _shade(s["beard"], 0.6))
    elif not s.get("goggles"):
        _box(d, 11, 14, 2, 1, _shade(skin, 0.65))

    # Capa de sombrero/tocado (region 32,0 - 64,16)
    if s.get("hat_band"):
        band = s["hat_band"]
        _box(d, 40, 8, 8, 2, band)
        _box(d, 32, 8, 8, 2, band)
        _box(d, 48, 8, 8, 2, band)
        _box(d, 56, 8, 8, 2, band)
    if s.get("sun_disc"):
        _box(d, 40, 0, 8, 8, (0xFF, 0xC1, 0x07))
        _box(d, 42, 2, 4, 4, (0xFF, 0x6D, 0x00))
    if s.get("ears"):
        _box(d, 40, 0, 2, 4, (0x00, 0x00, 0x00))
        _box(d, 46, 0, 2, 4, (0x00, 0x00, 0x00))
        _box(d, 40, 8, 2, 2, (0x00, 0x00, 0x00))
        _box(d, 46, 8, 2, 2, (0x00, 0x00, 0x00))

    # Torso (region 16,16 - 40,32)
    _box(d, 16, 16, 24, 16, robe)
    _box(d, 16, 20, 4, 12, robe_dark)
    _box(d, 28, 20, 4, 12, robe_dark)
    if s.get("cape"):
        _box(d, 32, 20, 8, 12, s["cape"])
    for i in range(4):                    # escote en V de acento
        _px(d, 20 + i, 20 + i, accent)
        _px(d, 27 - i, 20 + i, accent)
    _box(d, 23, 25, 2, 2, accent)         # simbolo en el pecho
    _box(d, 35, 24, 2, 2, accent)         # simbolo en la espalda
    _box(d, 20, 28, 8, 1, _shade(accent, 0.75))   # cinturon
    _box(d, 23, 28, 2, 1, accent)
    _box(d, 20, 29, 8, 3, robe_dark)      # falda de la tunica

    # Brazos (derecho 40,16 - 56,32; izquierdo 32,48 - 48,64)
    for (x, y) in [(40, 16), (32, 48)]:
        _box(d, x, y, 16, 16, robe)
        _box(d, x, y + 11, 16, 1, accent)         # borde de la manga
        _box(d, x, y + 13, 16, 3, skin)           # manos

    # Piernas (derecha 0,16 - 16,32; izquierda 20,48 - 36,64)
    for (x, y) in [(0, 16), (20, 48)]:
        _box(d, x, y, 16, 16, s["pants"])
        _box(d, x, y + 13, 16, 3, s["boots"])

    os.makedirs(TEX_ENTITY, exist_ok=True)
    path = os.path.join(TEX_ENTITY, g["id"] + ".png")
    img.save(path)
    print("escrito:", path)


def _rgb(color_int):
    return ((color_int >> 16) & 0xFF, (color_int >> 8) & 0xFF, color_int & 0xFF)


def gen_item_icons(g):
    primary, secondary = _rgb(g["egg"][0]), _rgb(g["egg"][1])
    gold, dark = (0xFF, 0xC1, 0x07), (0x2B, 0x2B, 0x2B)
    steel, wood = (0xCF, 0xD8, 0xDC), (0x78, 0x55, 0x32)

    # Icono del totem: gema con los colores del dios.
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(8, 1), (14, 8), (8, 15), (2, 8)], fill=primary + (255,), outline=gold + (255,))
    d.polygon([(8, 4), (11, 8), (8, 12), (5, 8)], fill=secondary + (255,))
    _px(d, 8, 8, (0xFF, 0xFF, 0xFF))
    os.makedirs(TEX_ITEM, exist_ok=True)
    img.save(os.path.join(TEX_ITEM, g["id"] + "_totem.png"))

    # Icono del arma segun su forma.
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    shape = g["shape"]
    if shape == "bolt":
        d.polygon([(9, 1), (4, 9), (7, 9), (5, 15), (12, 6), (8, 6), (11, 1)],
                  fill=(0xFF, 0xD5, 0x4F, 255), outline=(0xFF, 0x8F, 0x00, 255))
    elif shape == "trident":
        d.line([(8, 15), (8, 6)], fill=primary + (255,), width=2)
        for x in (4, 8, 12):
            d.line([(x, 7), (x, 2)], fill=steel + (255,), width=2)
        d.line([(4, 7), (12, 7)], fill=steel + (255,), width=2)
    elif shape == "fork":
        d.line([(8, 15), (8, 7)], fill=dark + (255,), width=2)
        for x in (5, 11):
            d.line([(x, 7), (x, 1)], fill=secondary + (255,), width=2)
        d.line([(5, 7), (11, 7)], fill=secondary + (255,), width=2)
    elif shape == "spear":
        d.line([(2, 14), (11, 5)], fill=wood + (255,), width=2)
        d.polygon([(11, 5), (14, 1), (15, 2), (12, 6)], fill=steel + (255,))
        _px(d, 10, 6, gold)
    elif shape == "hammer":
        d.line([(3, 13), (9, 7)], fill=wood + (255,), width=3)
        d.rectangle([7, 1, 15, 6], fill=steel + (255,), outline=dark + (255,))
        d.rectangle([10, 2, 12, 5], fill=primary + (255,))
    elif shape == "dagger":
        d.polygon([(8, 8), (13, 2), (14, 3), (10, 9)], fill=steel + (255,))
        d.line([(6, 8), (9, 11)], fill=gold + (255,), width=2)
        d.line([(6, 10), (3, 13)], fill=dark + (255,), width=2)
    elif shape == "staff":
        d.line([(5, 15), (10, 4)], fill=wood + (255,), width=2)
        d.ellipse([8, 0, 15, 7], fill=(0xFF, 0x8F, 0x00, 255), outline=gold + (255,))
        d.ellipse([10, 2, 13, 5], fill=(0xFF, 0xD5, 0x4F, 255))
    elif shape == "scythe":
        d.line([(4, 15), (10, 3)], fill=dark + (255,), width=2)
        d.line([(10, 3), (13, 2), (15, 4), (14, 7)], fill=steel + (255,), width=2)
        _px(d, 10, 3, gold)
    elif shape == "feather":
        d.polygon([(4, 14), (6, 6), (12, 1), (13, 2), (9, 10), (6, 14)],
                  fill=(0x00, 0xC8, 0x53, 255))
        d.line([(5, 13), (12, 2)], fill=(0x00, 0x69, 0x5C, 255), width=1)
        _px(d, 12, 1, gold)
    elif shape == "mask":
        d.rounded_rectangle([3, 2, 13, 14], radius=3, fill=primary + (255,),
                            outline=secondary + (255,))
        d.ellipse([4, 5, 7, 8], fill=(0xFF, 0xFF, 0xFF, 255))
        d.ellipse([9, 5, 12, 8], fill=(0xFF, 0xFF, 0xFF, 255))
        _px(d, 5, 6, dark)
        _px(d, 10, 6, dark)
        d.rectangle([6, 11, 10, 12], fill=(0xFF, 0xFF, 0xFF, 255))
    elif shape == "mirror":
        d.ellipse([3, 1, 13, 11], fill=(0xE0, 0xF7, 0xFA, 255), outline=gold + (255,), width=2)
        d.line([(8, 11), (8, 15)], fill=gold + (255,), width=2)
        _px(d, 6, 4, (0xFF, 0xFF, 0xFF))
        _px(d, 7, 3, (0xFF, 0xFF, 0xFF))
    elif shape == "katana":
        d.line([(4, 12), (13, 3)], fill=steel + (255,), width=2)
        _px(d, 14, 2, steel)
        d.line([(3, 11), (6, 14)], fill=gold + (255,), width=2)
        d.line([(2, 14), (4, 12)], fill=dark + (255,), width=2)
    elif shape == "macuahuitl":
        d.line([(4, 12), (11, 5)], fill=wood + (255,), width=5)
        for (x, y) in [(5, 8), (7, 6), (9, 4), (7, 10), (9, 8), (11, 6)]:
            _px(d, x, y, dark)
        d.line([(2, 14), (4, 12)], fill=dark + (255,), width=2)
    img.save(os.path.join(TEX_ITEM, g["weapon"] + ".png"))
    print("iconos escritos:", g["id"])


def gen_readme():
    rows = []
    for g in GODS:
        rows.append("| %s | %s | %d | %d | %s | %s |" % (
            g["name_es"], g["myth_es"], g["hp"], g["dmg"], g["ability_es"], g["weapon_es"]))
    table = "\n".join(rows)
    commands = "\n".join("/summon diosesmitologicos:%s" % g["id"] for g in GODS)
    return """# Dioses Mitológicos — 15 dioses jefes para Minecraft Java 1.20.1 (Forge 47.2.0)

Dioses de mitologías de todo el mundo como jefes: griega, nórdica, egipcia,
mexica, japonesa e hindú. Cada dios tiene barra de jefe, su propio templo/dungeon,
un ataque especial según su deidad y un arma legendaria que suelta al morir
(y que tú puedes usar con clic derecho).

## Cómo invocarlos

- **Tótem** (pestaña creativa "Dioses Mitológicos"): usa el tótem del dios
  sobre el suelo. Se construye su **templo/dungeon frente a ti** (15x15, con
  pilares, altar y un cofre con tesoro) y el dios aparece adentro.
  **¡Ojo!** El templo reemplaza los bloques del área: úsalo en un lugar plano
  y abierto, lejos de tu casa.
- **Huevo de aparición**: invoca solo al dios, sin templo.
- **Comando** (con trucos activados): `/summon diosesmitologicos:<id>`.

## Los 15 dioses

| Dios | Mitología | Vida | Daño | Ataque especial | Arma que suelta |
|---|---|---|---|---|---|
%s

Todas las armas pegan fuerte cuerpo a cuerpo y tienen poder con clic derecho:
rayos (Zeus y Thor), ola (Poseidón), invisibilidad (Hades), jabalina (Odín),
teletransporte (Loki), bola de fuego (Ra), Wither en área (Anubis), vuelo con
caída lenta (Quetzalcóatl), tormenta (Tláloc), ceguera y fuego (Amaterasu) y
embestida (Susanoo), escudo de la Égida (Atenea), rayo de fuego del tercer ojo (Shiva) y ola de fuego (Huitzilopochtli).

## Todos los comandos de invocación

```
%s
```

## Instalar

1. Instala Minecraft Forge 1.20.1 versión 47.2.0.
2. Copia el archivo `diosesmitologicos-1.0.0.jar` a la carpeta `mods`.
3. Entra a un mundo y busca los tótems, armas y huevos en la pestaña
   creativa **Dioses Mitológicos**.

## Compilar el .jar (si tienes solo la fuente)

Necesitas JDK 17. En la carpeta del proyecto ejecuta:

```
./gradlew build        (Linux/Mac)
gradlew.bat build      (Windows)
```

El .jar queda en `build/libs/diosesmitologicos-1.0.0.jar`.

## Cómo está hecho

Todo el mod se genera desde una sola tabla en `generador.py` (15 dioses). Una
enum `GodType` guarda las estadísticas, el ataque, el arma, la paleta de
bloques del templo y el loot de cada dios; una sola clase `GodBossEntity`
sirve para los 15 y `TempleBuilder` construye el dungeon. Las skins y los
iconos también los dibuja el generador. Si quieres cambiar la vida, el daño
o el loot de un dios, edita su línea en la tabla y corre
`python3 generador.py`.

## Advertencia

El código está revisado pero todavía no se ha compilado en ningún lado.
Si la compilación marca algún error, mándame el mensaje de error y lo corrijo.
""" % (table, commands)


def main():
    write(os.path.join(JAVA, "GodType.java"), gen_enum())
    write(os.path.join(JAVA, "DiosesMitologicos.java"), gen_main())
    write(os.path.join(JAVA, "ModEntities.java"), gen_entities())
    write(os.path.join(JAVA, "ModItems.java"), gen_items())
    write(os.path.join(JAVA, "ModCreativeTab.java"), gen_tab())
    write(os.path.join(JAVA, "TempleBuilder.java"), gen_temple())
    write(os.path.join(JAVA, "entity/GodBossEntity.java"), gen_entity())
    write(os.path.join(JAVA, "item/GodTotemItem.java"), gen_totem())
    write(os.path.join(JAVA, "item/GodWeaponItem.java"), gen_weapon())
    write(os.path.join(JAVA, "client/ClientSetup.java"), gen_client_setup())
    write(os.path.join(JAVA, "client/GodBossRenderer.java"), gen_renderer())
    write(os.path.join(LANG, "es_es.json"), gen_lang(True))
    write(os.path.join(LANG, "es_mx.json"), gen_lang(True))
    write(os.path.join(LANG, "en_us.json"), gen_lang(False))
    gen_models()
    for g in GODS:
        gen_skin(g)
        gen_item_icons(g)
    write(os.path.join(ROOT, "README.md"), gen_readme())
    print("OK: %d dioses generados." % len(GODS))


if __name__ == "__main__":
    main()
