# -*- coding: utf-8 -*-

#refactor - increase and decrease quality while staying within the 0-50 limit
def _increase_quality(self, item, amount):
    item.quality = min(50, item.quality + amount)

def _decrease_quality(self, item, amount):
    item.quality = max(0, item.quality - amount)

#refactor - separate item behaviours into sepearate fucntions 

def _update_standard_item(self, item):
    amount = 2 if item.sell_in <= 0 else 1
    _decrease_quality(self,item, amount)

def _update_aged_brie(self, item):
    amount = 1
    _increase_quality(self, item, amount)

def _update_backstage_pass(self, item):
    if item.sell_in > 10:
        amount = 1
        _increase_quality(self,item, amount)
    elif item.sell_in > 5:
        amount = 2
        _increase_quality(self,item, amount)
    elif item.sell_in > 0:
        amount = 3 
        _increase_quality(self,item, amount)
    else:
        item.quality = 0 

def _update_conjured_item(self, item):
    amount = 4 if item.sell_in <= 0 else 2
    _decrease_quality(self, item, amount)

    
class GildedRose(object):
    
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:

            if item.name.startswith("Sulfuras"):
                continue

            if item.name.startswith("Aged"):
                _update_aged_brie(self,item)
            elif item.name.startswith("Backstage passes"):
                _update_backstage_pass(self,item)
            elif item.name.startswith("Conjured"):
                _update_conjured_item(self,item)
            else:
                _update_standard_item(self, item)

            item.sell_in -= 1

   


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
