import os
import platform

import settings
from worlds.generic.Rules import exclusion_rules, set_rule
from BaseClasses import Location, Region, Entrance, Tutorial, Item, ItemClassification
from .Options import FNaFPOptions, fnafp_option_groups
from worlds.AutoWorld import World, WebWorld
from worlds.LauncherComponents import Component, components, Type, launch_subprocess
from multiprocessing import Process
from typing import List, Mapping, Any, Dict, ClassVar, Set
from Options import OptionError

from BaseClasses import Region, Tutorial
from worlds.AutoWorld import WebWorld, World
from .Regions import region_data_table
from .Items import item_table, FNaFPItem, game_items, filler_itemlist, system_items, extras_items, game_unlocks, \
    global_nights, good_ending_items
from .Locations import location_table, game_locations, nights_beat, extras_location, good_ending_locations, bonus_night_locations, challenge_locations
from .Rules import set_fnafp_rules, fnafp_goal


def start_client():
    from .FNaFPClient import main
    launch_subprocess(main, name="FNaFPClient")

components.append(Component("FNaF Pentalogy Client", func=start_client, component_type=Type.CLIENT))


class FNafPLocation(Location):
    game = "Five Nights at Freddy's Pentalogy"

class FNaFPSettings(settings.Group):
    class FNaFPSavePath(settings.UserFolderPath):
        """
        The save path of the FNaF Pentalogy
        """
        description = "your MMFApplications folder in Appdata/Roaming (%appdata%) or create it there if it doesn't exist yet"

    if platform.system() == "Linux":
        pentalogy_save_path: FNaFPSavePath = FNaFPSavePath(os.path.expanduser("~/.steam/steam/steamapps/compatdata/871720/pfx/drive_c/users"
                                                                    "/steamuser/AppData/Roaming/MMFApplications/"))
    else:
        pentalogy_save_path: FNaFPSavePath = FNaFPSavePath(os.path.expandvars("%appdata%/MMFApplications"))

    class FNaFPSteamPath(settings.UserFolderPath):
        """
        The path of your Steam Library
        """
        description = "the common folder of your Steam library where your games are installed"

    if platform.system() == "Linux":
        steam_path: FNaFPSteamPath = FNaFPSteamPath("~/.local/share/steam/steamapps/common")
    else:
        steam_path: FNaFPSteamPath = FNaFPSteamPath("C:/Program Files (x86)/Steam/steamapps/common")

    class FNaFPIndividualRelease(settings.Bool):
        """
        Allow players of the FNaF Pentalogy to individually release a single game at a time.
        """

    allow_indiv_release: FNaFPIndividualRelease | bool = False


class FNaFPWeb(WebWorld):
    tutorials = [Tutorial(
        "Multiworld Setup Tutorial",
        "A guide to setting up the Archipelago Five Nights at Freddy's Pentalogy software on your computer. This guide covers "
        "single-player, multiworld, and related software.",
        "English",
        "setup_en.md",
        "setup/en",
        ["Evi.Virus, Empressmango, Fewffwa, Richiepok"]
    )]
    option_groups = fnafp_option_groups

class FNaFPWorld(World):
    """
    The FNaF Pentalogy is a combination of the first 5 main line FNaF games (1-Sister Location)
    """
    game = "Five Nights at Freddy's Pentalogy"
    options_dataclass = FNaFPOptions
    options: FNaFPOptions
    web = FNaFPWeb()
    settings: ClassVar[FNaFPSettings]
    goal_conditions = {}
    sanities = {}
    randomized_systems = {}
    packed_systems = {}
    packed_cameras = {}
    tokens_in_pool = {}
    extras_on = {}
    item_name_to_id = {name: data.code for name, data in item_table.items()}
    location_name_to_id = {name: data.id for name, data in location_table.items()}
    data_version = 1
    missing_games = []
    extras_needed = {}
    cn_needed = {}

    # Add items to the itempool
    def create_items(self) -> None:
        if len(self.options.rand_games.value) >= 5 - len(self.missing_games):
            while True:
                try:
                    self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(self.random.choice([unlock for unlock in game_unlocks.keys() if unlock in self.items_to_add])))))
                    break
                except ValueError:
                    pass

        for game in ["FNaF1", "FNaF2", "FNaF3", "FNaF4", "FNaFSL"]:
            try:
                if game not in self.options.rand_games.value:
                    self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(f"{game} Unlock"))))
            except ValueError:
                pass

            try:
                self.push_precollected(self.create_item( self.items_to_add.pop(self.items_to_add.index(f"Night 1 Unlock ({game})"))))
            except ValueError:
                pass

            if "SL" not in game:
                gamep = f"{game[:4]}P{game[-1]}"
                try:
                    if "4" not in game and "Camerasanity" not in self.sanities[gamep]:
                        if self.packed_cameras[gamep]:
                            self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(f"Camera Pack ({game})"))))
                            for cam_item in [item for item in game_items[gamep] if "Cam " in item]:
                                self.items_to_add.remove(cam_item)
                        else:
                            self.items_to_add.remove(f"Camera Pack ({game})")
                            for cam_item in [item for item in game_items[gamep] if "Cam " in item]:
                                self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(cam_item))))

                except ValueError:
                    pass

                try:
                    if not self.randomized_systems[gamep]:
                        if self.packed_systems[gamep]:
                            self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(f"Utility Pack ({game})"))))
                            for system in system_items[gamep]:
                                self.items_to_add.remove(system)
                        else:
                            self.items_to_add.remove(f"Utility Pack ({game})")
                            for system in system_items[gamep]:
                                self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index(system))))
                except ValueError:
                    pass

        if self.options.global_nights.current_key == "true":
            self.push_precollected(self.create_item(self.items_to_add.pop(self.items_to_add.index("Night 1 Unlock (Global)"))))

        item_pool = [self.create_item(name) for name in self.items_to_add]
        empty_locations = len(self.multiworld.get_unfilled_locations(self.player))
        remaining_items_needed = empty_locations - len(item_pool)
        item_pool.extend(self.create_filler_items(remaining_items_needed))
        self.multiworld.itempool += item_pool

    def create_filler_items(self, item_slots: int) -> List[FNaFPItem]:
        filler_items = []
        for i in range(item_slots):
            if i < self.options.faztoken_bundles.value:
                filler_items.append(self.create_item("Faztoken Bundle"))
                self.tokens_in_pool[self.player] += 10

            elif self.random.randint(1, 100) <= self.options.faztoken_weight.value:
                filler_items.append(self.create_item("Faztoken"))
                self.tokens_in_pool[self.player] += 1
            else:
                if self.options.joke_filler.value and len(self.filler_pool) > 0:
                    filler_items.append(self.create_item(self.filler_pool.pop(self.filler_pool.index(self.random.choice(self.filler_pool)))))
                else:
                    filler_items.append(self.create_item("Fazgoo"))
        return filler_items

    def set_rules(self):
        set_fnafp_rules(self.multiworld, self.player, self.options, self.extras_on)

        self.multiworld.completion_condition[self.player] = lambda state: fnafp_goal(state, self.player)

    def generate_early(self) -> None:
        if not settings.get_settings()["fnafp_options"]["allow_indiv_release"] and self.options.individual_release:
            raise OptionError("Individual release is not allowed inside host.yaml! Either turn off individual release for the FNaF Pentalogy, or allow it inside host.yaml. If you wish to allow individual release inside host.yaml, set 'allow_indiv_release' to true under 'fnafp_options'. If you can't find this setting, open the FNaF Pentalogy Client, close it, and reopen host.yaml.")

        self.seed_id = []
        self.locs_in_pool = []
        self.items_to_add = []
        self.filler_pool = list(filler_itemlist)
        self.tokens_in_pool[self.player] = 0
        self.extras_needed[self.player] = False
        self.cn_needed[self.player] = False
        if "true_progressive" in self.options.global_nights.current_key:
            raise OptionError("Progressive nights are not yet implemented, please choose either 'true' or 'false' for Option: 'Global Nights'!")

        self.missing_games = ["FNaFP1", "FNaFP2", "FNaFP3", "FNaFP4", "FNaFPSL"]

        self.sanities = {
            "FNaFP1": self.options.fnaf1_sanities.value,
            "FNaFP2": self.options.fnaf2_sanities.value,
            "FNaFP3": self.options.fnaf3_sanities.value,
            "FNaFP4": self.options.fnaf4_sanities.value,
            "FNaFPSL": self.options.fnafsl_sanities.value
        }

        if self.options.death_link.value is True and "Scaresanity" in self.sanities:
            raise OptionError("Deathlink cannot be turned on with Scaresanity! Please turn off Deathlink or Scaresanity for every game to continue generation.")

        self.randomized_systems = {
            "FNaFP1": self.options.fnaf1_rand_sys.value,
            "FNaFP2": self.options.fnaf2_rand_sys.value,
            "FNaFP3": self.options.fnaf3_rand_sys.value,
            "FNaFP4": self.options.fnaf4_rand_sys.value,
        }

        self.packed_systems = {
            "FNaFP1": "Utility Pack" in self.options.fnaf1_packs.value,
            "FNaFP2": "Utility Pack" in self.options.fnaf2_packs.value,
            "FNaFP3": "Utility Pack" in self.options.fnaf3_packs.value,
            "FNaFP4": "Utility Pack" in self.options.fnaf4_packs.value
        }

        self.packed_cameras = {
            "FNaFP1": "Camera Pack" in self.options.fnaf1_packs.value,
            "FNaFP2": "Camera Pack" in self.options.fnaf2_packs.value,
            "FNaFP3": "Camera Pack" in self.options.fnaf3_packs.value
        }

        self.goal_conditions = {
            "FNaFP1": self.options.fnaf1_goal.current_key,
            "FNaFP2": self.options.fnaf2_goal.current_key,
            "FNaFP3": self.options.fnaf3_goal.current_key,
            "FNaFP4": self.options.fnaf4_goal.current_key,
            "FNaFPSL": self.options.fnafsl_goal.current_key
        }
        if "none" not in self.options.fnaf1_goal.current_key:
            self.prepare_game("FNaFP1")
            self.extras_on["FNaFP1"] = False

        if "none" not in self.options.fnaf2_goal.current_key:
            self.prepare_game("FNaFP2")
            self.extras_on["FNaFP2"] = False

        if "none" not in self.options.fnaf3_goal.current_key:
            self.prepare_game("FNaFP3")
            self.extras_on["FNaFP3"] = False

        if "none" not in self.options.fnaf4_goal.current_key:
            self.prepare_game("FNaFP4")
            self.extras_on["FNaFP4"] = False

        if "none" not in self.options.fnafsl_goal.current_key:
            self.prepare_game("FNaFPSL")
            self.extras_on["FNaFPSL"] = False

        if len(self.missing_games) == 5:
            raise OptionError("You can't generate a world with all games disabled!")

        if self.options.global_nights.current_key == "true":
            self.items_to_add.extend(global_nights)
            if self.options.fnaf1_goal.current_key in ["none", "main_nights"] and self.options.fnaf2_goal.current_key in ["none", "main_nights"] and self.options.fnaf3_goal.current_key in ["none", "main_nights"] and self.options.fnaf4_goal.current_key in ["none", "main_nights"] and self.options.fnafsl_goal.current_key in ["none", "main_nights"]:
                self.items_to_add.remove("Night 6 Unlock (Global)")
            if not self.cn_needed[self.player]:
                self.items_to_add.remove("Custom Night Unlock (Global)")
            if not self.extras_needed[self.player]:
                self.items_to_add.remove("Extras Unlock (Global)")
            if self.options.fnaf4_goal.current_key == "none" or (self.options.fnaf4_goal.current_key == "main_nights" and "Randomized extras" not in self.sanities["FNaFP4"]):
                self.items_to_add.remove("Night 7 Unlock (Global)")
            if self.options.fnaf4_goal.current_key in ["none", "main_nights", "all_nights"]:
                self.items_to_add.remove("Night 8 Unlock (Global)")

    def generate_basic(self) -> None:
        self.seed_id += [self.random.randint(0, 19873) for _ in range(7)]

    def prepare_game(self, game: str):
        self.missing_games.remove(game)
        disabled_sanities = ["Hoursanity",
                             "Scaresanity",
                             "Loresanity",
                             "Camerasanity",
                             "Randomized extras"]

        if ("Randomized extras" not in self.sanities[game] and
                (("4" not in game and self.goal_conditions[game] not in ["main_nights", "all_nights"]) or
                ("4" in game and self.goal_conditions[game] in ["all_challenges", "max_mode", "everything"]))):
            disabled_sanities.remove("Randomized extras")
            self.sanities[game].add("Randomized extras")

        if "SL" in game and self.goal_conditions[game] == "main_nights":
            ennard_sanities = ["Hoursanity",
                               "Camerasanity"]
            for sanity in ennard_sanities:
                if sanity in self.sanities[game]:
                    disabled_sanities.append(sanity)
                    self.sanities[game].remove(sanity)

        self.extras_on[game] = "Randomized extras" in self.sanities[game]
        if game in ["FNaFP1", "FNaFP2"] and self.extras_on[game]:
            self.cn_needed[self.player] = True
        elif (game in ["FNaFP3", "FNaFP4"] and self.extras_on[game]) or "FNaFPSL" == game:
            self.extras_needed[self.player] = True

        items_removed = []
        disabled_sanities = [option for option in disabled_sanities if option not in self.sanities[game]]
        locs_removed = []

        for sanity in disabled_sanities:
            locs_removed.extend([location for location in game_locations[game].values() if sanity in location])
            if game not in ["FNaFP4", "FNaFPSL"] and sanity in "Randomized extras":
                items_removed.extend(extras_items[game])
                locs_removed.extend(extras_location[game])

        if game not in ["FNaFP4", "FNaFPSL"] and "Camerasanity" in self.sanities[game]:
            if self.packed_cameras[game]:
                items_removed.extend([item for item in game_items[game] if "Cam " in item])
            else:
                game_name = game.replace("P", "")
                items_removed.append(f"Camera Pack ({game_name})")

        if "FNaFPSL" not in game and self.randomized_systems[game]:
            if self.packed_systems[game]:
                items_removed.extend(system_items[game])
            else:
                game_name = game.replace("P", "")
                items_removed.append(f"Utility Pack ({game_name})")

        if self.goal_conditions[game] == "main_nights":
            locs_removed.extend(bonus_night_locations[game])
            if game != "FNaFPSL":
                items_removed.append(f"Night 6 Unlock ({game.replace("P", "")})")

            match game:
                case "FNaFP2":
                    if not self.extras_on[game]:
                        locs_removed.extend(["Fool Withered Golden Freddy (FNaF2)", "Scaresanity: Withered Golden Freddy (FNaF2)"])
                case "FNaFP4":
                    items_removed.extend(extras_items[game])
                    locs_removed.append("Put Back Together (FNaF4)")
                    if not self.extras_on[game]:
                        locs_removed.extend(extras_location[game])
                        locs_removed.append("Scaresanity: Nightmare Balloon Boy (FNaF4)")
                    else:
                        items_removed.remove("Extras Unlock (FNaF4)")
                        items_removed.remove("Night 7 Unlock (FNaF4)")
                        locs_removed = [loc for loc in locs_removed if not (loc == "Beat Night 7 (FNaF4)" or
                                                                            ("Hoursanity" in loc and "Night 7" in loc and "Hoursanity" in self.sanities[game]))]
                case "FNaFPSL":
                    items_removed.append("Ennard Night Unlock (FNaFSL)")
                    locs_removed.extend(["Scaresanity: Ennard (FNaFSL)", "Loresanity: House Camera Access (FNaFSL)"])
        elif "2" in game and self.goal_conditions[game] not in ["max_mode", "everything"]:
            locs_removed.append("Beat Challenge: Golden Freddy (FNaF2)")
        elif "4" in game:
            if self.goal_conditions[game] in ["main_nights", "all_nights"]:
                locs_removed.extend([loc for loc in list(location_table.keys()) if "Night 8" in loc])
                if not self.extras_on[game]:
                    locs_removed.extend(list(challenge_locations["FNaFP4"].keys()))
                    locs_removed.extend(["Beat Challenge: Blind Mode + Mad Freddy + Insta-Foxy (FNaF4)", "Scaresanity: Nightmare Balloon Boy (FNaF4)"])
                items_removed.append("Night 8 Unlock (FNaF4)")
            elif self.goal_conditions[game] in "all_challenges":
                locs_removed.append("Beat Challenge: Blind Mode + Mad Freddy + Insta-Foxy (FNaF4)")
        if "4" in game and self.goal_conditions[game] != "main_nights":
            self.extras_needed[self.player] = True

        if self.options.global_nights.current_key == "true":
            items_removed.extend([item for item in game_items[game] if "Night " in item and ":" not in item])
            items_removed.extend([item for item in game_items[game] if "Custom Night Unlock" in item])
            items_removed.extend([item for item in game_items[game] if "Extras Unlock" in item])

        if "3" in game and not self.options.good_ending.value:
            locs_removed.extend(good_ending_locations)
            items_removed.extend(good_ending_items)

        locations = [location for location in game_locations[game].values() if location not in locs_removed]
        locations.extend([name for name in list(nights_beat[game].keys()) if name not in locs_removed and ("Hoursanity" not in name or "Hoursanity" in self.sanities[game])])
        items = [item for item in game_items[game] if item not in items_removed]
        self.locs_in_pool.extend(locations)
        self.items_to_add.extend(items)

    def create_regions(self) -> None:
        # Create regions.
        for region_name in region_data_table.keys():
            region = Region(region_name, self.player, self.multiworld)
            self.multiworld.regions.append(region)

        # Create locations.
        for region_name, region_data in region_data_table.items():
            region = self.multiworld.get_region(region_name, self.player)
            locations = {
                location_name: location_data.id for location_name, location_data in location_table.items() if
                location_data.region == region_name and location_name in self.locs_in_pool
            }

            region.add_locations(locations, FNafPLocation)
            region.add_exits(region_data_table[region_name].connecting_regions)

    def fill_slot_data(self) -> Dict[str, object]:
        return {
            "seed_identifier": "".join(str(i) for i in self.seed_id),
            "goal_conditions": self.goal_conditions,
            "loresanity_on": [game for game, sanities in self.sanities.items() if "Loresanity" in sanities],
            "good_ending": bool(self.options.good_ending.value),
            "easy_ennard": bool(self.options.easy_ennard.value),
            "price": self.options.fazshop_price.current_key,
            "missing_games": self.missing_games,
            "death_link": bool(self.options.death_link.value),
            "dl_amnesty": self.options.dl_amnesty.value,
            "totalfaztokens": self.tokens_in_pool[self.player],
            "individual_release": bool(self.options.individual_release.value)
        }

    def create_item(self, name: str) -> FNaFPItem:
        return FNaFPItem(name, item_table[name].classification, item_table[name].code, self.player)

    def create_event(self, name: str, classification: ItemClassification) -> Item:
        return FNaFPItem(None, classification, None, self.player)

