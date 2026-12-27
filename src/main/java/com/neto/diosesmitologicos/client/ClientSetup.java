package com.neto.diosesmitologicos.client;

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
