1. What do move(), special_move(), and use() have in common?
  They are shared method names implemented across different classes so one function can call the same method on any object that has it.

2. How does this show polymorphism in a gaming context?
   Different characters or items respond to the same action (special_move() or use()) with their own unique effects without needing separate handler functions for each class.

3. Other examples where the same action behaves differently by character or item:
   Other examples are attack() on a Knight (sword), Archer (arrow), or Mage (spell) equip() on a Shield (defense) or Boots (speed)
   
