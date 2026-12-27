package com.neto.diosesmitologicos;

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
