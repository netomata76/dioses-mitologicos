package com.neto.diosesmitologicos.client;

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
