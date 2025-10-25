class Superhero:
    """Base class for all superheroes"""
    
    def __init__(self, name, secret_identity, powers, weakness, costume_color):
        # Public attributes
        self.name = name
        self.costume_color = costume_color
        
        # Protected attributes (convention with single underscore)
        self._secret_identity = secret_identity
        self._weakness = weakness
        
        # Private attributes (name mangling with double underscore)
        self.__powers = powers
        self.__energy_level = 100
        self.__is_transformed = False
    
    # Public methods
    def introduce(self):
        return f"I am {self.name}, defender of justice! 🦸"
    
    def use_power(self, power_name):
        if power_name in self.__powers:
            if self.__energy_level >= 10:
                self.__energy_level -= 10
                return f"{self.name} uses {power_name}! ⚡ (Energy: {self.__energy_level}%)"
            else:
                return f"{self.name} is too exhausted to use {power_name}! 💤"
        return f"{self.name} doesn't have the power: {power_name}"
    
    def rest(self):
        self.__energy_level = min(100, self.__energy_level + 30)
        return f"{self.name} rests and recovers energy! 🌙 (Energy: {self.__energy_level}%)"
    
    # Protected method
    def _transform(self):
        self.__is_transformed = not self.__is_transformed
        status = "transformed" if self.__is_transformed else "normal"
        return f"{self.name} {status}! ✨"
    
    # Private method
    def __calculate_power_level(self):
        return len(self.__powers) * 20 + self.__energy_level
    
    # Getter methods (encapsulation)
    def get_power_level(self):
        return self.__calculate_power_level()
    
    def get_powers(self):
        return self.__powers.copy()  # Return copy to prevent modification
    
    def get_secret_identity(self):
        return f"Classified: {self._secret_identity.split()[0]} ***"
    
    # Setter methods
    def add_power(self, new_power):
        if new_power not in self.__powers:
            self.__powers.append(new_power)
            return f"{self.name} gained a new power: {new_power}! 🎉"
        return f"{self.name} already has {new_power}"
    
    def set_costume(self, new_color):
        old_color = self.costume_color
        self.costume_color = new_color
        return f"{self.name} changed costume from {old_color} to {new_color}! 👕"


class TechHero(Superhero):
    """Tech-based superhero inheriting from Superhero"""
    
    def __init__(self, name, secret_identity, powers, weakness, costume_color, gadgets, ai_assistant):
        super().__init__(name, secret_identity, powers, weakness, costume_color)
        self.gadgets = gadgets
        self.ai_assistant = ai_assistant
        self.__battery_level = 100
    
    def use_gadget(self, gadget_name):
        if gadget_name in self.gadgets:
            if self.__battery_level >= 15:
                self.__battery_level -= 15
                return f"{self.name} activates {gadget_name}! 🤖 (Battery: {self.__battery_level}%)"
            else:
                return f"Battery too low for {gadget_name}! 🔋"
        return f"{self.name} doesn't have {gadget_name}"
    
    def recharge(self):
        self.__battery_level = 100
        return f"{self.name}'s tech is fully recharged! ⚡"
    
    def hack_system(self):
        return f"{self.name} uses {self.ai_assistant} to hack into the system! 💻"
    
    # Override parent method
    def introduce(self):
        return f"I am {self.name}, technology is my power! My AI {self.ai_assistant} assists me! 🦾"


class MagicHero(Superhero):
    """Magic-based superhero inheriting from Superhero"""
    
    def __init__(self, name, secret_identity, powers, weakness, costume_color, spell_book, mana_pool=100):
        super().__init__(name, secret_identity, powers, weakness, costume_color)
        self.spell_book = spell_book
        self.__mana_pool = mana_pool
        self.__familiar = None
    
    def cast_spell(self, spell_name):
        if spell_name in self.spell_book:
            mana_cost = self.spell_book[spell_name]
            if self.__mana_pool >= mana_cost:
                self.__mana_pool -= mana_cost
                return f"✨ {self.name} casts {spell_name}! (Mana: {self.__mana_pool}/100)"
            else:
                return f"Not enough mana to cast {spell_name}! 🔮"
        return f"Spell '{spell_name}' not in spell book!"
    
    def meditate(self):
        self.__mana_pool = min(100, self.__mana_pool + 40)
        return f"{self.name} meditates and restores mana! 🧘 (Mana: {self.__mana_pool}%)"
    
    def summon_familiar(self, familiar_name):
        self.__familiar = familiar_name
        return f"{self.name} summons {familiar_name} as a familiar! 🐉"
    
    # Override parent method
    def _transform(self):
        result = super()._transform()
        if "transformed" in result:
            self.__mana_pool += 20  # Magic boost when transformed
        return result + " Magic aura intensifies! 🔥"


# Demonstration
if __name__ == "__main__":
    print("=" * 50)
    print("🦸‍♂️ SUPERHERO UNIVERSE DEMONSTRATION")
    print("=" * 50)
    
    # Create superheroes
    captain_lightning = Superhero(
        name="Captain Lightning",
        secret_identity="Barry Spark",
        powers=["Super Speed", "Lightning Blast", "Time Manipulation"],
        weakness="Rubber",
        costume_color="Blue and Yellow"
    )
    
    iron_tech = TechHero(
        name="Iron Tech",
        secret_identity="Tony Circuits",
        powers=["Flight", "Strength Boost", "Energy Blasts"],
        weakness="EMP",
        costume_color="Red and Gold",
        gadgets=["Repulsor Rays", "Jet Boots", "AI Shield"],
        ai_assistant="J.A.R.V.I.S."
    )
    
    mystic_mage = MagicHero(
        name="Mystic Mage",
        secret_identity="Morgana Spellweaver",
        powers=["Telekinesis", "Element Control", "Illusions"],
        weakness="Iron",
        costume_color="Purple and Silver",
        spell_book={"Fireball": 20, "Heal": 30, "Teleport": 40, "Shield": 15}
    )
    
    # Demonstrate polymorphism
    heroes = [captain_lightning, iron_tech, mystic_mage]
    
    print("\n🎭 HERO INTRODUCTIONS (Polymorphism):")
    for hero in heroes:
        print(f"  - {hero.introduce()}")
    
    print("\n⚡ POWER USAGE:")
    print(f"  - {captain_lightning.use_power('Super Speed')}")
    print(f"  - {iron_tech.use_gadget('Jet Boots')}")
    print(f"  - {mystic_mage.cast_spell('Fireball')}")
    
    print("\n🛡️ ENCAPSULATION DEMONSTRATION:")
    print(f"  - Captain Lightning's secret identity: {captain_lightning.get_secret_identity()}")
    print(f"  - Power level: {captain_lightning.get_power_level()}")
    print(f"  - Powers: {captain_lightning.get_powers()}")
    
    print("\n🎨 CUSTOMIZATION:")
    print(f"  - {captain_lightning.add_power('Thunder Clap')}")
    print(f"  - {captain_lightning.set_costume('Black and Blue')}")
    
    print("\n🔧 TECH HERO SPECIAL FEATURES:")
    print(f"  - {iron_tech.hack_system()}")
    print(f"  - {iron_tech.use_gadget('Repulsor Rays')}")
    
    print("\n🔮 MAGIC HERO SPECIAL FEATURES:")
    print(f"  - {mystic_mage.summon_familiar('Dragon Spirit')}")
    print(f"  - {mystic_mage._transform()}")  # Protected method
    print(f"  - {mystic_mage.cast_spell('Teleport')}")
    
    print("\n💤 REST AND RECOVERY:")
    print(f"  - {captain_lightning.use_power('Lightning Blast')}")
    print(f"  - {captain_lightning.use_power('Lightning Blast')}")
    print(f"  - {captain_lightning.use_power('Lightning Blast')}")
    print(f"  - {captain_lightning.rest()}")
    
    print("\n" + "=" * 50)
    print("🎯 DEMONSTRATION COMPLETE!")
    print("=" * 50)