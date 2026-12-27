package com.neto.diosesmitologicos;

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
