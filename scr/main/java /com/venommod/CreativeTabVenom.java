package com.venommod.venom;

import net.minecraft.creativetab.CreativeTabs;
import net.minecraft.init.Items;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.util.ResourceLocation;
import net.minecraftforge.fml.common.registry.ForgeRegistries;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

public class CreativeTabVenom extends CreativeTabs {
    public static final CreativeTabVenom INSTANCE = new CreativeTabVenom();
    private CreativeTabVenom() { super(Reference.MOD_ID); }
    @SideOnly(Side.CLIENT)
    @Override public ItemStack getTabIconItem() {
        Item icon = ForgeRegistries.ITEMS.getValue(new ResourceLocation(Reference.MOD_ID, "venom_logo"));
        return new ItemStack(icon == null || icon == Items.AIR ? Items.NETHER_STAR : icon);
    }
}
