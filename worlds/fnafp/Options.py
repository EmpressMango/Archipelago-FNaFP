from dataclasses import dataclass
from Options import PerGameCommonOptions, Range, Toggle, ItemSet, DeathLink, Choice, OptionGroup, OptionSet


# class GoalConAdditional(Choice):
#     """
#     none = No additional Goal Requirments
#     macguffin_hunt = You will need to get x amount of [insert macguffin item name] to Goal
#     check_percentage = You will need to get a certain percentage of your checks to Goal
#     lore_keeper = You will need to see every little bit of lore to Goal
#     all_jumpscares = You need to see all jumpscares to goal
#     """
#     display_name = "Additional Goal Conditions"
#     option_none = 0
#     option_macguffin_hunt = 1
#     option_check_percentage = 2
#     option_lore_keeper = 3
#     option_all_jumpscares = 4
#     default = 0

class LogicDifficulty(Choice):
    """
    Decide when some checks should be in Logic, PICK WITH CAUTION, YOU MIGHT GET STUCK IF YOU PICK SOMETHING RANDOMLY!
    Normal: Each Location has Logic that makes sense, needing QoL items (like Door Lights) for certain Locations.
    Loose: Each location has logic that makes sense, not needing QoL items (like Door Lights) though.
    """
    display_name = "Logic Difficulty"
#    option_strict = 0
    option_normal = 1
    option_loose = 2
#    option_rng = 3
    default = 1

class DeathLinkAmnesty(Range):
    """
    The number of times you have to die to send a death link to everyone.
    """
    display_name = "Death Link Amnesty"
    default = 3
    range_start = 1
    range_end = 10

class RandomizedGameUnlocks(OptionSet):
    """
    Which games access should be randomized into the multiworld?
    Include the game's name you want to enable. (FNaF1, FNaF2, FNaF3, FNaF4, FNaFSL)
    If you randomize all game's access, you will start with a random game already enabled.
    """
    display_name = "Randomized Game Unlocks"
    valid_keys = {
        "FNaF1",
        "FNaF2",
        "FNaF3",
        "FNaF4",
        "FNaFSL"
    }
    default = {}

class GlobalNights(Choice):
    """
    Are nights unlocked globally across every game?

    true = The received night will be unlocked to every game
    true_progressive = Nights will be unlocked for every game progressively **NOT YET IMPLEMENTED**
    false = The received night will be unlocked to a specific game at a time
    """
    display_name = "Global Nights"
    option_true = 0
    option_true_progressive = 1
    option_false = 2
    default = 2

class FaztokenWeight(Range):
    """
    The percentage of filler items to be turned into Faztokens.
    Faztokens can be used in the upgrades shop
    """
    display_name = "Faztoken Weight"
    default = 75
    range_start = 10
    range_end = 99

class FaztokenBundles(Range):
    """
    The amount of Faztokens bundles that should be put into the pool.
    Each Faztoken Bundle contains 10 Faztokens.
    """
    display_name = "Faztoken Bundles"
    default = 0
    range_start = 0
    range_end = 10

class FazshopPrice(Choice):
    """
    How much the Items in the Faz-Shop should cost!
    Cheap = College costs less.
    Regular = Regular pricing.
    Expensive = Rent got higher.
    """
    # Based on Pool = The price changes on how many Faztokens are in the current pool.
    display_name = "FazShop Price"
    default = 1
    option_cheap = 0
    option_regular = 1
    option_expensive = 2
    option_based_on_pool = 3


#
# # class RemnantWeight(Range):
# #     """
# #     TODO
# #     The percentage of filler items to be turned into Remnant.
# #     **Remnant currently has no use!**
# #     """
# #     default = 5
# #     range_start = 5
# #     range_end = 10
#

class IndividualRelease(Toggle):
    """
    Release the FNaF games separately?
    (A Release sends out the remaining items from a world/game that releases/goals)
    **To play with this setting, you MUST inform the host that they need to enable 'allow_indiv_release' under 'fnafp_options' inside host.YAML!**
    """
    display_name = "Individual Release"
    default = 0

class IncludeJokeFiller(Toggle):
    """
    Include joke items filler items that don't add any value.
    """
    display_name = "Joke Filler items"
    default = 1

class GoalConFNaF1(Choice):
    """
    Select your goal for FNaF 1

    none = The game will be disabled
    main_nights = Night 1 to 5 will need to be completed to Goal FNaF 1
    all_nights = Night 1 to 6 will need to be completed to Goal FNaF 1
    max_mode = 20/20/20/20 will need to be completed to Goal FNaF 1
    everything = Night 1 to 6 and 20/20/20/20 will need to be completed to Goal FNaF 1
    """
    display_name = "Goal Condition FNaF 1"
    option_none = 0
    option_main_nights = 1
    option_all_nights = 2
    option_max_mode = 3
    option_everything = 4
    default = 1

class FNaF1Sanities(OptionSet):
    """
    What Sanities do you want to enable for FNaF1 ?
    Include the sanities name you want to enable.

    Possible sanities are:
    - *Hoursanity*: Include each Hour survived to be a Location (Adds 42 locations + 7 with custom night)
    - *Scaresanity*: Include each Jumpscare to be a Location (Adds 5 locations) **Incompatible with DeathLink!**
    - *Loresanity*: Include each "Lore" and "Easter Egg" to be a location (Adds 12 locations)
    - *Camerasanity*: Include viewing each animatronic on each camera to be a location (Adds 19 locations)
                      Also randomizes each Camera into the Multiworld (Adds 11 Progression items)
    - *Randomized extras*: Include FNaF 1's Custom Night in the Pool? (Adds 5 locations)
    """

    display_name = "FNaF 1 Sanities"
    valid_keys = {
        "Hoursanity",
        "Scaresanity",
        "Loresanity",
        "Camerasanity",
        "Randomized extras"
    }
    default = {"Hoursanity", "Scaresanity", "Loresanity", "Camerasanity", "Randomized extras"}

class RandomizeSystemsFNaF1(Toggle):
    """
    Randomize the doors, and door lights into the Multiworld? (Adds 4 Progression items)
    """
    display_name = "Randomize Utilities FNaF 1"
    default = 1

class FNaF1Packs(OptionSet):
    """
    Which packs do you want on for FNaF 1?

    Possible packs are:
    - Utility Pack - You get all the Utility for FNaF 1 when found (Only works if Utilities are randomized for this game)
    - Camera Pack - You get all cameras for FNaF 1 when found (Only works if Camerasanity is on for this game)
    """
    display_name = "FNaF 1 Packs"
    valid_keys = {
        "Utility Pack",
        "Camera Pack"
    }
    default = {"Utility Pack", "Camera Pack"}

class ProgressiveNightsFNaF1(Toggle):
    """
    Should every night be unlocked progressively with each item in FNaF 1?
    """
    display_name = "Progressive Nights FnaF 1"
    default = 0

class GoalConFNaF2(Choice):
    """
    Select your goal for FNaF 2

    none = The game will be disabled
    main_nights = Night 1 to 5 will need to be completed to Goal FNaF 2
    all_nights = Night 1 to 6 will need to be completed to Goal FNaF 2
    all_challenges = All challenges will need to be completed to Goal FNaF 2
    max_mode = Challenge: Golden Freddy will need to be completed to Goal FNaF 2
    everything = Night 1 to 6 and all challenges will need to be completed to Goal FNaF 2
    """
    display_name = "Goal Condition FNaF 2"
    option_none = 0
    option_main_nights = 1
    option_all_nights = 2
    option_all_challenges = 3
    option_max_mode = 4
    option_everything = 5
    default = 1

class FNaF2Sanities(OptionSet):
    """
    What Sanities do you want to enable for FNaF 2?
    Include the sanities name you want to enable.

    Possible sanities are:
    - *Hoursanity*: Include each Hour survived to be a Location (Adds 49 locations)
    - *Scaresanity*: **Incompatible with DeathLink!** Include each Jumpscare to be a Location (Adds 11 locations)
    - *Loresanity*: Include each "Lore" and "Easter Egg" to be a location (Adds 15 locations)
    - *Camerasanity*: Include viewing each animatronic on each camera to be a location (Adds 35 locations)
                      Also randomizes each Camera into the Multiworld (Adds 12 Progression items)
    - *Randomized extras*: Include FNaF 2's Custom Night in the Pool? (Adds 10 locations)
    """

    display_name = "FNaF 2 Sanities"
    valid_keys = {
        "Hoursanity",
        "Scaresanity",
        "Loresanity",
        "Camerasanity",
        "Randomized extras"
    }
    default = {"Hoursanity", "Scaresanity", "Loresanity", "Camerasanity", "Randomized extras"}

class RandomizeSystemsFNaF2(Toggle):
    """
    Randomize The mask, flashlight and vent lights into the Multiworld? (Adds 4 Progression items)
    """
    display_name = "Randomize Utilities FNaF 2"
    default = 1

class FNaF2Packs(OptionSet):
    """
    Which packs do you want on for FNaF 2?

    Possible packs are:
    - Utility Pack - You get all the Utility for FNaF 2 when found (Only works if Utilities are randomized for this game)
    - Camera Pack - You get all cameras for FNaF 2 when found (Only works if Camerasanity is on for this game)
    """
    display_name = "FNaF 2 Packs"
    valid_keys = {
        "Utility Pack",
        "Camera Pack"
    }
    default = {"Utility Pack", "Camera Pack"}

class ProgressiveNightsFNaF2(Toggle):
    """
    Should every night be unlocked progressively with each item in FNaF 2?
    """
    display_name = "Progressive Nights FnaF 2"
    default = 0

class GoalConFNaF3(Choice):
    """
    Select your goal for FNaF 3

    none = The game will be disabled
    main_nights = Night 1 to 5 will need to be completed to Goal FNaF 3
    main_aggressive_nights = Aggressive Night 1 to 5 will need to be completed to Goal FNaF 3
    all_nights = Night 1 to 6 will need to be completed to Goal FNaF 3
    max_mode = Aggressive Nightmare will need to be completed to Goal FNaF 3
    everything = Night 1 to 6 and Aggressive Night 1 to 6 will need to be completed to Goal FNaF 3
    """
    display_name = "Goal Condition FNaF 3"
    option_none = 0
    option_main_nights = 1
    option_main_aggressive_nights = 2
    option_all_nights = 3
    option_max_mode = 4
    option_everything = 5
    default = 1

class FNaF3Sanities(OptionSet):
    """
    What Sanities do you want to enable for FNaF 3?
    Include the sanities name you want to enable.

    Possible sanities are:
    - *Hoursanity*: Include each Hour survived to be a Location (Adds 42 locations, 84 with aggressive Nights)
    - *Scaresanity*: **Incompatible with DeathLink!** Include each Jumpscare to be a Location (Adds 7 locations)
    - *Loresanity*: Include each "Lore" and "Easter Egg" to be a location (Adds 9 locations)
    - *Camerasanity*: Include viewing each animatronic on each camera to be a location (Adds 22 locations)
                      Also randomizes each Camera into the Multiworld (Adds 15 Progression items)
    - *Randomized extras*: Include FNaF 3's Aggressive mode in the Pool? (Adds 6 locations)
    """
    display_name = "FNaF 3 Sanities"
    valid_keys = {
        "Hoursanity",
        "Scaresanity",
        "Loresanity",
        "Camerasanity",
        "Randomized extras"
    }
    default = {"Hoursanity", "Scaresanity", "Loresanity", "Camerasanity", "Randomized extras"}

class RandomizeSystemsFNaF3(Toggle):
    """
    Randomize every system's reboot, the audio lure and vent seals into the Multiworld? (Adds 6 Progression items)
    """
    display_name = "Randomize Utilities FNaF 3"
    default = 1

class FNaF3Packs(OptionSet):
    """
    Which packs do you want on for FNaF 3?

    Possible packs are:
    - Utility Pack - You get all the Utility for FNaF 3 when found (Only works if Utilities are randomized for this game)
    - Camera Pack - You get all cameras for FNaF 3 when found (Only works if Camerasanity is on for this game)
    """
    display_name = "FNaF 3 Packs"
    valid_keys = {
        "Utility Pack",
        "Camera Pack"
    }
    default = {"Utility Pack", "Camera Pack"}

class GoodEnding(Toggle):
    """
    The completion of the Good Ending will be required to goal
    """
    display_name = "Good Ending"
    default = 0

class ProgressiveNightsFNaF3(Toggle):
    """
    Should every night be unlocked progressively with each item in FNaF 3?
    """
    display_name = "Progressive Nights FnaF 3"
    default = 0

class GoalConFNaF4(Choice):
    """
    Select your goal for FNaF 4

    none = The game will be disabled
    main_nights = Night 1 to 5 will need to be completed to Goal FNaF 4
    all_nights = Night 1 to 7 will need to be completed to Goal FNaF 4
    night_8 = 20/20/20/20 will need to be completed to Goal FNaF 4
    all_challenges = All challenges will need to be completed to Goal FNaF 4 (Minus the max mode)
    max_mode = A night with Blind Mode, Mad Freddy, and Insta-Foxy will need to be completed to Goal FNaF 4
    everything = Night 1 to 8 and all challenges will need to be completed to Goal FNaF 4
    """
    display_name = "Goal Condition FNaF 4"
    option_none = 0
    option_main_nights = 1
    option_all_nights = 2
    option_night_8 = 3
    option_all_challenges = 4
    option_max_mode = 5
    option_everything = 6
    default = 1

class FNaF4Sanities(OptionSet):
    """
    What Sanities do you want to enable for FNaF 4?
    Include the sanities name you want to enable.

    Possible sanities are:
    - *Hoursanity*: Include each Hour survived to be a Location (Adds 56 locations)
    - *Scaresanity*: **Incompatible with DeathLink!** Include each Jumpscare to be a Location (Adds 13 locations)
    - *Loresanity*: Include each "Lore" and "Easter Egg" to be a location (Adds 4 locations)
    - *Randomized extras*: Include FNaF 4's Extra Challenges in the Pool? (Adds 11 locations)
    """

    display_name = "FNaF 4 Sanities"
    valid_keys = {
        "Hoursanity",
        "Scaresanity",
        "Loresanity",
        "Randomized extras"
    }
    default = {"Hoursanity", "Scaresanity", "Loresanity", "Randomized extras"}

class RandomizeSystemsFNaF4(Toggle):
    """
    Randomize the doors, closet and flashlight into the Multiworld? (Adds 4 Progression items)
    """
    display_name = "Randomize Utilities FNaF 4"
    default = 1

class FNaF4Packs(OptionSet):
    """
    Which packs do you want on for FNaF 4?

    Possible packs are:
    - Utility Pack - You get all the Utility for FNaF 4 when found (Only works if Utilities are randomized for this game)

    *There is only one now but more could be added later*
    """
    display_name = "FNaF 4 Packs"
    valid_keys = {
        "Utility Pack"
    }
    default = {"Utility Pack"}

class ProgressiveNightsFNaF4(Toggle):
    """
    Should every night be unlocked progressively with each item in FNaF 4?
    """
    display_name = "Progressive Nights FnaF 4"
    default = 0

class GoalConFNaFSL(Choice):
    """
    Select your goal for FNaF SL

    none = The game will be disabled
    main_nights = Night 1 to 5 will need to be completed to Goal FNaF SL
    all_nights = Night 1 to 5 and Ennard Night will need to be completed to Goal FNaF SL

    **NOTE receiving death links only works on Night 4 and Ennard Night as of now!**
    """
    display_name = "Goal Condition FNaF SL"
    option_none = 0
    option_main_nights = 1
    option_all_nights = 2
    default = 1

class FNaFSLSanities(OptionSet):
    """
    What Sanities do you want to enable for FNaF SL?
    Include the sanities name you want to enable.

    Possible sanities are:
    - *Hoursanity*: Include each Hour survived in Ennard night to be a Location (Adds 7 locations)
    - *Scaresanity*: **Incompatible with DeathLink!** Include each Jumpscare to be a Location (Adds 9 locations)
    - *Camerasanity*: Include viewing Ennard on each camera to be a location (Adds 7 locations)
    - *Loresanity*: Include each "Lore" and "Easter Egg" to be a location (Adds 13 locations)
    """
    display_name = "FNaF SL Sanities"
    valid_keys = {
        "Hoursanity",
        "Scaresanity",
        "Loresanity",
        "Camerasanity",
    }
    default = {"Hoursanity", "Scaresanity", "Loresanity", "Camerasanity"}

class EasyEnnard(Toggle):
    """
    Ennard Night becomes available form the Main menu if you have Night 5 and Keycard unlocked.
    """
    display_name = "Easy Ennard"
    default = 0

class ProgressiveNightsFNaFSL(Toggle):
    """
    Should every night be unlocked progressively with each item in FNaF Sister Location?
    """
    display_name = "Progressive Nights FnaF SL"
    default = 0

@dataclass
class FNaFPOptions(PerGameCommonOptions):
    # additonal_goal: GoalConAdditional
    fnaf1_goal: GoalConFNaF1
    fnaf2_goal: GoalConFNaF2
    fnaf3_goal: GoalConFNaF3
    fnaf4_goal: GoalConFNaF4
    fnafsl_goal: GoalConFNaFSL
    fnaf1_sanities: FNaF1Sanities
    fnaf2_sanities: FNaF2Sanities
    fnaf3_sanities: FNaF3Sanities
    fnaf4_sanities: FNaF4Sanities
    fnafsl_sanities: FNaFSLSanities
    fnaf1_rand_sys: RandomizeSystemsFNaF1
    fnaf2_rand_sys: RandomizeSystemsFNaF2
    fnaf3_rand_sys: RandomizeSystemsFNaF3
    fnaf4_rand_sys: RandomizeSystemsFNaF4
    fnaf1_packs: FNaF1Packs
    fnaf2_packs: FNaF2Packs
    fnaf3_packs: FNaF3Packs
    fnaf4_packs: FNaF4Packs
    good_ending: GoodEnding
    easy_ennard: EasyEnnard
    death_link: DeathLink
    dl_amnesty: DeathLinkAmnesty
    global_nights: GlobalNights
    rand_games: RandomizedGameUnlocks
    # fnaf1_prog_nights: ProgressiveNightsFNaF1
    # fnaf2_prog_nights: ProgressiveNightsFNaF2
    # fnaf3_prog_nights: ProgressiveNightsFNaF3
    # fnaf4_prog_nights: ProgressiveNightsFNaF4
    # fnafsl_prog_nights: ProgressiveNightsFNaFSL
    faztoken_weight: FaztokenWeight
    faztoken_bundles: FaztokenBundles
    fazshop_price: FazshopPrice
    joke_filler: IncludeJokeFiller
    logic_difficulty: LogicDifficulty
    individual_release: IndividualRelease

fnafp_option_groups = [
    OptionGroup(
        "General Options",
        [LogicDifficulty, DeathLink, DeathLinkAmnesty, IndividualRelease, RandomizedGameUnlocks, GlobalNights, FaztokenWeight, FazshopPrice, FaztokenBundles, IncludeJokeFiller]
    ),
    OptionGroup(
        "FNaF 1 Options",
        [GoalConFNaF1, FNaF1Sanities, RandomizeSystemsFNaF1, FNaF1Packs]
    ),
    OptionGroup(
        "FNaF 2 Options",
        [GoalConFNaF2, FNaF2Sanities, RandomizeSystemsFNaF2, FNaF2Packs]
    ),
    OptionGroup(
        "FNaF 3 Options",
        [GoalConFNaF3, FNaF3Sanities, RandomizeSystemsFNaF3, FNaF3Packs, GoodEnding]
    ),
    OptionGroup(
        "FNaF 4 Options",
        [GoalConFNaF4, FNaF4Sanities, RandomizeSystemsFNaF4, FNaF4Packs]
    ),
    OptionGroup(
        "FNaF SL Options",
        [GoalConFNaFSL, FNaFSLSanities, EasyEnnard]
    ),
]
