from gilded_rose import Item, GildedRose

def test_normal_item_decreases_quality():
    items = [Item("Normal Item", 10, 20)]

    GildedRose(items).update_quality()

    assert items[0].sell_in == 9
    assert items[0].quality == 19

def test_normal_item_degrades_twice_as_fast_after_sell_date():
    items = [Item("Normal Item", 0, 20)]

    GildedRose(items).update_quality()

    assert items[0].sell_in == -1
    assert items[0].quality == 18

def test_quality_cant_be_less_than_zero():
    items = [Item("Normal Item", 10, 0)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 9
    assert items[0].quality == 0

def test_aged_brie_increases_quality():
    items = [Item("Aged Brie", 10, 5)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 9
    assert items[0].quality == 6

def test_aged_brie_quality_cant_exceed_50():
    items = [Item("Aged Brie", 10, 50)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 9
    assert items[0].quality == 50

def test_Sulfuras_quality_and_sellin_doesnt_change():
    items = [Item("Sulfuras, Hand of Ragnaros", 10, 10)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 10
    assert items[0].quality == 10

def test_backstagepass_quality_increases_1_sellin_gt_10():
    items = [Item("Backstage passes to a TAFKAL80ETC concert", 11, 10)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 10
    assert items[0].quality == 11

def test_backstagepass_quality_increases_2_sellin_lte_10_gt_5():
    items = [Item("Backstage passes to a TAFKAL80ETC concert", 10, 10)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 9
    assert items[0].quality == 12

def test_backstagepass_quality_increases_3_sellin_lte_5_gt_0():
    items = [Item("Backstage passes to a TAFKAL80ETC concert", 5, 10)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == 4
    assert items[0].quality == 13

def test_backstagepass_quality_0_sellin_0():
    items = [Item("Backstage passes to a TAFKAL80ETC concert", 0, 10)]
    
    GildedRose(items).update_quality()
    
    assert items[0].sell_in == -1
    assert items[0].quality == 0


def test_conjured_item_degrades_twice_as_fast():
    items = [Item("Conjured item", 10, 20)]

    GildedRose(items).update_quality()

    assert items[0].sell_in == 9
    assert items[0].quality == 18


