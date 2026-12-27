package com.neto.diosesmitologicos;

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
