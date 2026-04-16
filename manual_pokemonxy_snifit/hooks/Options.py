# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions
# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value
from typing import Type, Any


####################################################################
# NOTE: At the time that options are created, Manual has no concept of the multiworld or its own world.
#       Options are defined before the world is even created.
#
# Example of creating your own option:
#
#   class MakeThePlayerOP(Toggle):
#       """Should the player be overpowered? Probably not, but you can choose for this to do... something!"""
#       display_name = "Make me OP"
#
#   options["make_op"] = MakeThePlayerOP
#
#
# Then, to see if the option is set, you can call is_option_enabled or get_option_value.
#####################################################################

class GameVersion(Choice):
    """Choose which game you are playing. 
    This only matters if you are shuffling Mega Evolutions."""
    display_name = "Game Version"
    option_X = 1
    option_Y = 2
    default = 1

class Async(DefaultOnToggle):
    """Adds all location checks that are only accessable after North Lumiose (including areas you backtrack to).
    """
    display_name = "Async"
    
class HiddenItems(Toggle):
    """Shuffles hidden items into the pool."""
    display_name = "Hidden Items"
    default = False

class DowsingMachine(Toggle):
    """Hidden items require the Dowsing Machine in logic.
    """
    display_name = "Dowsing Machine Logic"
    default = True

class NPCItems(Toggle):
    """Shuffles optional items given to you by NPCs into the pool."""
    display_name = "NPC Items"
    default = True

class BerryTrees(Toggle):
    """Adds checks for berry trees."""
    display_name = "Berry Trees"
    default = False

class ShopTMs(Toggle):
    """Includes checks for TMs that have to be purchased. 6 Badges will be required for these to be in logic.
    (This does nothing if your goal is Defeat Clemont)
    
    CAUTION: SOME OF THE TMS ARE VERY EXPENSIVE AND WILL TAKE A LONG TIME TO AFFORD. USE AT YOUR OWN RISK.
    (Or you can just say you got them, but that would be frowned upon)"""
    display_name = "Shop TMs"
    default = False

class MegaEvolutions(Choice):
    """All: The Mega Ring and all Mega Stones are shuffled. Mega Stones and (possible) Mega Evolutions are locations.

    Exclude Rare: Same as 'All', but exclude the Mega Evolution check for Ampharos, as Mareep is only found in a 35% horde encounter.
    Stones Only: The Mega Ring and all Mega Stones are shuffled. Mega Stones are locations. Mega Evolutions are not locations.
    None: The Mega Ring and Mega Stones are not shuffled. Mega Stones and Mega Evolutions are not locations. Many are not obtainable pre-Elite Four.
    
    NOTE: If shuffling encounters through Universal Pokemon Randomizer, pick one of the bottom 2 options or there will be logic bugs."""
    display_name = "Mega Evolutions"
    option_All = 1
    option_Exclude_Rare = 2
    option_Stones_Only = 3        
    option_None = 4
    default = 4  

class RollerSkates(Toggle):
    """Shuffle the Roller Skates. If false, you start with them (since they can logically be picked up in sphere 1)."""
    display_name = "Roller Skates"
    default = False

class SkateTricks(Toggle):
    """Shuffles the Skate Tricks into item pool and adds their location checks. Also adds the 2 Lost Hotel checks that require learning them."""
    display_name = "Skate Tricks"
    default = True

class Backgroundsanity(Choice):
    """Adds checks for destroying the natural objects that can appear in the background of battles.
    Also adds the 5 categories of moves (13 total moves) needed to destroy these objects into the pool.

    NOTES: Randomizing TMs with Universal Pokemon Randomizer is not recommended if Backgroundsanity is turned on 
           Background objects on beaches (except Azure Bay) and Frost Cavern will not be in logic until you get any Fishing Rod.
           Route 17 objects require the Mamoswine Liscence

    Basic: Only includes checks for destroying each type of object once.
    All: Includes checks for destroying each object in every non post-game location they can appear once.
    
    THIS IS A MEME AND WILL BE REALLY ANNOYING. YOU HAVE BEEN WARNED. Have fun :)"""
    display_name = "Backgroundsanity"
    option_Off = 1
    option_Basic = 2
    option_All = 3
    default = 1

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["game_version"] = GameVersion
    options["hidden_items"] = HiddenItems
    options["dowsing_machine"] = DowsingMachine
    options["npc_items"] = NPCItems
    options["berry_trees"] = BerryTrees
    options["shop_tms"] = ShopTMs  
    options["mega_evolutions"] = MegaEvolutions
    options["roller_skates"] = RollerSkates
    options["skate_tricks"] = SkateTricks
    options["backgroundsanity"] = Backgroundsanity
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options

    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
