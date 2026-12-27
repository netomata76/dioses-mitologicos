package com.neto.diosesmitologicos;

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
