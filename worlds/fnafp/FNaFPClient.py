from typing import Dict, List, Set, ClassVar

import bsdiff4
import platform
import math

from BaseClasses import ItemClassification
from settings import get_settings
from .FNaFPClientData import base_saves, get_deathlink_msg, goals_completed
from .Locations import location_table, game_locations, nights_beat, challenge_locations
from .Items import item_table, game_items, game_unlocks
from . import FNaFPSettings, FNaFPWorld, system_items
from CommonClient import *

class FNaFPCommandProcessor(ClientCommandProcessor):
    def __init__(self, ctx: CommonContext):
        super().__init__(ctx)

    def _cmd_patch(self, selected_game):
        """
        Patches the respective game by typing fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command.
        Looks for game files in Archipelago/FNaF Pentalogy/Unpatched Games.
        Type all if you want to patch all 5 games, will skip games that are not found.
        """
        games = {
            "fnaf1": "FNaF",
            "fnaf2": "FNaF 2",
            "fnaf3": "FNaF 3",
            "fnaf4": "FNaF 4",
            "fnafsl": "FNaF SL",
            "all": "all 5 FNaF games"
        }

        if selected_game in games.keys():
            game_paths = {
                "fnaf1": "FiveNightsatFreddys",
                "fnaf2": "FiveNightsatFreddys2",
                "fnaf3": "FiveNightsatFreddys3",
                "fnaf4": "FiveNightsatFreddys4",
                "fnafsl": "SisterLocation"
            }
            patch_path = os.path.join(os.getcwd(), "FNaF Pentalogy")
            skipped_games = []
            if selected_game.lower() == "all":
                patching_games = 5
                for game in game_paths.keys():
                    try:
                        with open(os.path.join(patch_path, "Unpatched Games", f"{game_paths[game]}.exe"), "rb") as file:
                            patched_exe = bsdiff4.patch(file.read(), get_patch(game))
                        with open(os.path.join(patch_path, f"{games[game]} Archipelago.exe"), "wb") as file:
                            file.write(patched_exe)
                    except FileNotFoundError:
                        skipped_games.append(games[game])
            else:
                patching_games = 1

                try:
                    with open(os.path.join(patch_path, "Unpatched Games", f"{game_paths[selected_game]}.exe"), "rb") as file:
                        patched_exe = bsdiff4.patch(file.read(), get_patch(selected_game))
                    with open(os.path.join(patch_path, f"{games[selected_game]} Archipelago.exe"), "wb") as file:
                        file.write(patched_exe)
                except FileNotFoundError:
                    skipped_games.append(games[selected_game])

            if len(skipped_games) == patching_games:
                self.output(f"Couldn't patch any games. Are you sure your games are in Archipelago/FNaF Pentalogy/Unpatched Games?")
            else:
                if len(skipped_games) > 0:
                    self.output(
                        f"Successfully patched {5 - len(skipped_games)} games! Couldn't patch {", ".join(skipped_games)} because they weren't found")
                else:
                    self.output(f"Successfully patched {games[selected_game]}!")
        else:
            self.output(f"Invalid parameter: '{selected_game}'. Please type fnaf1, fnaf2, fnaf3, fnaf4, fnafsl or all after the command")

    def _cmd_auto_patch(self):
        """
        Patches all games found in the selected steam directory.
        Will skip games that are not found.
        """
        # TODO ACTUALLY IMPLEMENT THE SETTINGS API!
        steam_path = get_settings()["fnafp_options"]["steam_path"].browse()

        try:
            if "common" not in steam_path:
                self.output("Selected path is not the common folder!")
            else:
                games = {
                    "fnaf1": "FNaF",
                    "fnaf2": "FNaF 2",
                    "fnaf3": "FNaF 3",
                    "fnaf4": "FNaF 4",
                    "fnafsl": "FNaF SL",
                    "all": "all 5 FNaF games"
                }
                game_paths = {
                    "fnaf1": "Five Nights at Freddy's/FiveNightsatFreddys",
                    "fnaf2": "Five Nights at Freddy's 2/FiveNightsatFreddys2",
                    "fnaf3": "Five Nights at Freddy's 3/FiveNightsatFreddys3",
                    "fnaf4": "FiveNightsatFreddys4/FiveNightsatFreddys4",
                    "fnafsl": "Five Nights at Freddy's Sister Location/SisterLocation"
                }
                patch_path = os.path.join(os.getcwd(), "FNaF Pentalogy")
                skipped_games = []
                for game in game_paths.keys():
                    try:
                        with open(os.path.join(steam_path, f"{game_paths[game]}.exe"), "rb") as file:
                            patched_exe = bsdiff4.patch(file.read(), get_patch(game))
                        with open(os.path.join(patch_path, f"{games[game]} Archipelago.exe"), "wb") as file:
                            file.write(patched_exe)
                    except FileNotFoundError:
                        skipped_games.append(games[game])

                if len(skipped_games) == 5:
                    self.output(f"Couldn't find any games to patch. Are you sure that's where your games are installed?")
                else:
                    if len(skipped_games) > 0:
                        self.output(f"Successfully patched {5 - len(skipped_games)} games! Couldn't patch {" ".join(skipped_games)} because they weren't found")
                    else:
                        self.output(f"Successfully patched {games["all"]}!")
        except TypeError:
            pass

    # TODO Can override value in host.yaml
    def _cmd_set_path(self, path):
        """Redirect to proper save data folder. Use this command if you're not on Windows before connecting!"""
        self.ctx.save_path = path

        self.output(f"Changed to the following directory: {self.ctx.save_path}")

    def _cmd_check_path(self):
        """Check current save data folder. (Use before connecting!)"""
        self.output(f"Current save path: {self.ctx.save_path}")

    def _cmd_launch(self):
        """Start the FNaF Pentalogy launcher (Should only use if you close the launcher)"""
        if platform.system() == "Linux":
            self.output("The launch command is not supported on Linux.")
        else:
            if not self.ctx.connected:
                self.output("Please connect to the multiworld before using this command.")
            else:
                start_launcher()

    def _cmd_reset(self, game):
        """
        Reset your game save by typing fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command.
        (Use if items you previously had access to no longer work and resync didn't work)
        """
        if not self.ctx.connected:
            self.output("Please connect to the multiworld before using this command.")
        else:
            games = {
                "fnaf1": "FNaF 1",
                "fnaf2": "FNaF 2",
                "fnaf3": "FNaF 3",
                "fnaf4": "FNaF 4",
                "fnafsl": "FNaF SL"
            }
            if game in games:
                self.output(f"Resetting {games[game]}...")
                self.ctx.reset_game(games[game].replace(" ", "P"))
                self.ctx.resync(games[game].replace(" ", "P"))
                self.output(f"Successfully reset {games[game]}!")
            else:
                self.output(f"Invalid parameter: '{game}'. Please type fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command")

    def _cmd_resync(self, game):
        """
        Resyncs your game with the server typing fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command.
        (Use if items didn't get added to game. Items are only added if they aren't filler)
        """
        if not self.ctx.connected:
            self.output("Please connect to the multiworld before using this command.")
        else:
            games = {
                "fnaf1": "FNaF 1",
                "fnaf2": "FNaF 2",
                "fnaf3": "FNaF 3",
                "fnaf4": "FNaF 4",
                "fnafsl": "FNaF SL"
            }
            if game in games:
                self.output(f"Resyncing {games[game]}...")
                self.ctx.resync(games[game].replace(" ", "P"))
                self.output(f"Successfully resynced {games[game]}!")
            else:
                self.output(f"Invalid parameter: '{game}'. Please type fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command")

    def _cmd_release_game(self, game):
            """
            Release an individual game by typing fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command.
            """
            if not self.ctx.connected:
                self.output("Please connect to the multiworld before using this command.")
            else:
                if get_settings()["server_options"]["release_mode"] == "disabled" or not get_settings()["fnafp_options"]["allow_indiv_release"]:
                    self.output("Releasing games is disabled!")
                elif get_settings()["server_options"]["release_mode"] == "auto":
                    self.output("Manual releasing games is disabled!")
                else:
                    games = {
                        "fnaf1": "FNaFP1",
                        "fnaf2": "FNaFP2",
                        "fnaf3": "FNaFP3",
                        "fnaf4": "FNaFP4",
                        "fnafsl": "FNaFPSL"
                    }
                    if game in games:
                        self.ctx.games_released[games[game]] = True
                    else:
                        self.output(
                            f"Invalid parameter: '{game}'. Please type fnaf1, fnaf2, fnaf3, fnaf4 or fnafsl after the command")


class FNaFPContext(CommonContext):
    game = "Five Nights at Freddy's Pentalogy"
    items_handling = 0b111  # recieve all items
    command_processor = FNaFPCommandProcessor
    settings: ClassVar[FNaFPSettings] = FNaFPWorld.settings
    game_path = ""
    save_path = ""
    last_scare = ""
    deathlink_start = False

    def __init__(self, server_address=None, password=None):
        super().__init__(server_address, password)
        self.game = "Five Nights at Freddy's Pentalogy"
        self.last_item_index = 0
        self.connected = False
        self.items_handled = []
        self.pack_items_handled = []
        self.deathlink_active = False
        self.good_ending = False
        self.client_started = True
        self.individual_release = False
        self.easy_ennard = False
        self.dl_deaths_required = 1
        self.dl_progress = 0
        self.notifications_inqueue: Dict[str, str] = {}
        self.games_in_world = ["FNaFP1", "FNaFP2", "FNaFP3", "FNaFP4", "FNaFPSL"]
        self.loresanity_enabled = []
        self.games_active = []
        self.seed_id = ""
        self.shop_price = ""
        self.last_save_time = 0
        self.faztokens = 0
        self.total_faztoken = 0

        self.save_path = get_settings()["fnafp_options"]["pentalogy_save_path"]

        self.save_task = None
        self.goal_conditions = {}
        self.goal_target = {
            "FNaFP1": 0,
            "FNaFP2": 0,
            "FNaFP3": 0,
            "FNaFP4": 0,
            "FNaFPSL": 0
        }
        self.games_goaled = {
            "FNaFP1": False,
            "FNaFP2": False,
            "FNaFP3": False,
            "FNaFP4": False,
            "FNaFPSL": False
        }
        self.games_released = {
            "FNaFP1": False,
            "FNaFP2": False,
            "FNaFP3": False,
            "FNaFP4": False,
            "FNaFPSL": False
        }

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect()

    def on_package(self, cmd, args):
        # Called for every packet after base handling
        if cmd == "Connected":
            if self.save_path == "":
                raise FileNotFoundError("Save path not set before connecting, use the 'set_path' command and try again")

            self.connected = True

            if len(args["slot_data"]["missing_games"]) > 0:
                for game in args["slot_data"]["missing_games"]:
                    if game in self.games_in_world:
                        self.games_in_world.remove(game)

            self.seed_id = args["slot_data"]["seed_identifier"]
            self.loresanity_enabled = args["slot_data"]["loresanity_on"]
            self.shop_price = args["slot_data"]["price"]
            self.easy_ennard = args["slot_data"]["easy_ennard"]
            self.total_faztoken = args["slot_data"]["totalfaztokens"]

            self.load_save()

            if self.save_task and not self.save_task.done():
                self.save_task.cancel()
            self.save_task = asyncio.create_task(self.save_watcher(), name="save_watcher")

            self.goal_conditions = args["slot_data"]["goal_conditions"].copy()

            self.individual_release = args["slot_data"]["individual_release"] and get_settings()["fnafp_options"]["allow_indiv_release"]

            self.set_goal_targets()

            if "FNaFP3" in self.games_in_world and args["slot_data"]["good_ending"]:
                self.good_ending = True
                self.goal_target["FNaFP3"] += 1

            if args["slot_data"]["death_link"]:
                self.deathlink_active = True
                async_start(self.enable_death_link())
            if args["slot_data"]["dl_amnesty"]:
                self.dl_deaths_required = args["slot_data"]["dl_amnesty"]

            if self.client_started:
                self.client_started = False
                start_launcher()

        if cmd == "ReceivedItems":
            new_items = list(set(args['items']) - set(self.items_handled))
            for item in new_items:
                self.handle_item(NetworkItem(*item))
            self.watcher_event.set()

    async def enable_death_link(self):
        await self.update_death_link(True)

    # runs the client GUI
    def run_gui(self):
        from kvui import GameManager

        class FNaFPManager(GameManager):
            logging_pairs = [
                ("Client", "Archipelago")
            ]
            # TODO update version number every release
            base_title = f"FNaF Pentalogy Archipelago Client 0.1.3 | Archipelago"

        self.ui = FNaFPManager(self)
        self.ui_task = asyncio.create_task(self.ui.async_run(), name="UI")

    # watches the save
    async def save_watcher(self):
        while not self.exit_event.is_set():
            try:
                for save in set(self.games_active):
                    path = f"{self.save_path}/{save}"
                    if os.path.exists(path):
                        await self.process_save_update(save)

                if "DeathLink" in self.tags:
                    path = f"{self.save_path}/FNaFPLauncher_AP"
                    if os.path.exists(path):
                        mtime = os.path.getmtime(path)
                        if mtime != self.last_save_time:
                            await self.check_death()
            except Exception as err:
                logger.exception(f"Uncaught error: {err} while running the save watcher (continuing)")

            await asyncio.sleep(0.5)

    # handles receiving items
    def handle_item(self, item: NetworkItem):
        item_name = self.item_names.lookup_in_game(item.item, "Five Nights at Freddy's Pentalogy")
        game_id = item_table[item_name].game_id
        if "-" not in game_id:
            if "Faztoken" in item_name:
                self.update_save(f"FNaFPLauncher_AP", game_id, item=item)

            elif "Global" in item_name:
                for game in self.games_in_world:
                    self.update_save(f"{game}_AP", game_id, item=item)

            else:
                for game in self.games_in_world:
                    if item_name in game_items[game]:
                        if item_name in game_unlocks:
                            added_game = [game for game in self.games_in_world if game.replace("P", "") in item_name][0]
                            self.games_active.append(added_game)
                            # loggerinfo(f"Launcher's content atm: {self.read_save("FNaFPLauncher_AP")}")
                            if f"{game_id}=1" not in (self.read_save(f"{game}_AP") or []):
                                self.reset_game(added_game, unlock=True)
                            self.update_save(f"{game}_AP", game_id, item=item)

                        elif "Pack" in item_name:
                            self.handle_pack(game, item_name, item=item)

                        else:
                            self.update_save(f"{game}_AP", game_id, item=item)
        else:
            self.items_handled.append(item)

        self.items_received.append(NetworkItem(*item))

    def handle_pack(self, game: str, pack: str, item: NetworkItem):
        game_ids = self.add_pack_content(game, pack)

        if set(game_ids) <= (set(self.pack_items_handled)):
            self.pack_items_handled.clear()
            self.items_handled.append(item)

    def add_pack_content(self, game: str, pack: str) -> List[str]:
        if "Cam" in pack:
            game_ids = [item_table[item].game_id for item in game_items[game] if "Cam " in item]
        else:
            game_ids = [item_table[item].game_id for item in system_items[game]]

        for game_id in game_ids:
            self.update_save(f"{game}_AP", game_id, pack=True)

        return game_ids

    # handles receiving deathlink
    def on_deathlink(self, data: dict):
        super().on_deathlink(data)
        # self.deathlink_start = True
        self.update_save("FNaFPLauncher_AP", "deathlink")
        # async_start(self.deathlink_reset())

    # async def deathlink_reset(self):
    #     await asyncio.sleep(0)
    #     if self.deathlink_start:
    #         self.deathlink_start = False
    # self.update_save("FNaFPLauncher_AP", "deathlink", "0")

    # DeathLink check for death in game
    async def check_death(self):
        content = self.read_save("FNaFPLauncher_AP")
        if content is not None and len(content) >= 1:
            if "DeathLink" in self.tags and "deathlinksend=1" in content:
                # logger.info("deathlinksend found in save....")
                self.dl_progress += 1
                if self.dl_progress == self.dl_deaths_required:
                    self.dl_progress = 0
                    await self.send_death(get_deathlink_msg(self.username, self.last_scare))
                else:
                    logger.info(f"Death link progress: {self.dl_progress}/{self.dl_deaths_required}")

                self.update_save("FNaFPLauncher_AP", "deathlinksend", "0")
                self.update_save("FNaFPLauncher", "dl_progress", str(self.dl_progress))

        # self.last_save_time = os.path.getmtime(f"{self.save_path}/FNaFPLauncher_AP")

    # finds new checks cleared and sends them to archipelago
    async def process_save_update(self, save):
        # logger.info(f"Processing save for: {save}")
        content = self.read_save(save)
        locations_checked: set[int] = set()
        if content is not None and len(content) >= 1:
            goal_progress = 0
            for line in content:
                # logger.info(f"Processing line: {line}")
                if "=1" in line:
                    # logger.info(f"The following line contains '=1': {line}")
                    set_id = line.split('=')[0]

                    try:
                        # logger.info(f"Possible locations in Game locations for save: {save}: {game_locations[save]}")
                        location = game_locations[save][set_id]
                        if "DeathLink" in self.tags and "Scaresanity" in location:
                            self.update_save(save, set_id, "0")
                            self.last_scare = location[13:location.index(" (")].replace("Room", "").replace("Bed", "").replace("Closet", "")

                        # Add progress to Sister Location goal (Nights 1-5)
                        if "SL" in save and "beat" in set_id:
                            goal_progress += 1

                        elif "goodend" in set_id and self.good_ending:
                            goal_progress += 1

                        elif save in ["FNaFP1", "FNaFP2", "FNaFP4"]:
                            # Update goal progress (max modes for 1, 2 and 4)
                            if self.goal_conditions[save] in ["max_mode", "everything"]:
                                if "FNaFP1" in save and "420" in set_id:
                                    goal_progress += 1
                                elif "FNaFP2" in save and "CN10" in set_id:
                                    goal_progress += 1
                                elif "FNaFP4" in save and "maxmode" in set_id:
                                    goal_progress += 1

                            # Update goal progress (challenges)
                            if save not in "FNaFP1" and self.goal_conditions[save] in ["all_challenges", "everything"]:
                                if location in challenge_locations[save]:
                                    goal_progress += 1

                        # logger.info(f"Found location: '{location}' with setID: {set_id}")

                        locations_checked.add(location_table[location].id)
                    except KeyError:
                        # logger.info(f"Did not find basic location with setID: '{set_id}' checking for night beaten")
                        try:
                            locations = [name for name, loc_id in nights_beat[save].items() if set_id == loc_id]

                            # Update goal progress
                            match self.goal_conditions[save]:
                                case "main_nights":
                                    if "aggr" not in set_id and int(set_id[5]) <= 5:
                                        goal_progress += 1

                                case "main_aggressive_nights":
                                    if "aggr" in set_id and int(set_id[9]) <= 5:
                                        goal_progress += 1

                                case "all_nights":
                                    if "4" not in save:
                                        if "aggr" not in set_id and int(set_id[5]) <= 6:
                                            goal_progress += 1
                                    else:
                                        if int(set_id[5]) <= 7:
                                            goal_progress += 1

                                case "night_8":
                                    if "night86am" in set_id:
                                        goal_progress += 1

                                case "max_mode":
                                    if "aggrnight66am" in set_id:
                                        goal_progress += 1

                                case "everything":
                                    if save in ["FNaFP1", "FNaFP2"]:
                                        if "night76am" not in set_id:
                                            goal_progress += 1
                                    else:
                                        goal_progress += 1

                            if "SL" in save and "night6beat" == set_id:
                                goal_progress -= 1

                            for location in locations:
                                locations_checked.add(location_table[location].id)
                        except (IndexError, ValueError):
                            pass

            # logger.info(f"Progress towards goal for {save} : {goal_progress}/{self.goal_target[save]}")
            if goal_progress == self.goal_target[save]:
                self.games_goaled[save] = True
                launcher_content = self.read_save("FNaFPLauncher_AP")
                if (launcher_content is not None and self.goal_target[save] != 0
                        and f"{goals_completed[save]}=1" not in launcher_content):
                    logger.info(f"Completed goal for {save.replace('P', ' ')}!")
                    self.update_save("FNaFPLauncher_AP", goals_completed[save])
                    if "auto" in get_settings()["server_options"]["release_mode"] and self.individual_release:
                        locations_checked.update([data.id for name, data in location_table.items() if name in game_locations[save].values() or name in nights_beat[save].keys()])

            if self.games_released[save] and self.individual_release:
                if get_settings()["server_options"]["release_mode"] in ["goal"] and not self.games_goaled[save]:
                    logger.info(f"You have not goaled in {save.replace('P', ' ')} yet!")
                    self.games_released[save] = False

                elif get_settings()["server_options"]["release_mode"] != "auto":
                    locations_checked.update([data.id for name, data in location_table.items() if name in game_locations[save].values() or name in nights_beat[save].keys()])

            elif self.games_released[save] and not self.individual_release:
                logger.info("Individual game releases are disabled!")
                self.games_released[save] = False

            victory = True
            for game in self.games_goaled.keys():
                # logger.info(f"Progress towards goal for {game} : {self.goal_progress[game]}/{self.goal_target[game]}")
                if not self.games_goaled[game]:
                    victory = False

            if not self.finished_game and victory:
                await self.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
                self.finished_game = True

            new_locations = [location for location in locations_checked if location not in self.checked_locations]

            if new_locations:
                await self.send_msgs([{
                    "cmd": "LocationChecks",
                    "locations": list(new_locations)
                }])
            # loggerinfo(f"Finished processing save for: {save}")

    # Adds received items to the game
    def update_save(self, file: str, game_id: str, new_value="1", item: NetworkItem = None, pack = False):
        save_file = self.read_save(file)
        if save_file is not None:
            new_item = True
            if "faztoken_bundle" in game_id:
                new_value = str(self.faztokens + 10)
            elif "faztoken" in game_id:
                new_value = str(self.faztokens + 1)
            for line in save_file:
                if game_id == "faztoken_bundle":
                    if "faztoken=" in line:
                        new_item = False
                        save_file[save_file.index(line)] = f"faztoken={new_value}"
                        break
                elif f"{game_id}=" in line:
                    new_item = False
                    save_file[save_file.index(line)] = f"{game_id}={new_value}"
                    break

            while True:
                try:
                    if new_item:
                        if game_id == "faztoken_bundle":
                            with open(f"{self.save_path}/{file}", 'a') as fa:
                                fa.write(f"\nfaztoken={new_value}")
                        else:
                            with open(f"{self.save_path}/{file}", 'a') as fa:
                                fa.write(f"\n{game_id}={new_value}")
                    else:
                        with open(f"{self.save_path}/{file}", 'w') as fw:
                            fw.write("\n".join(save_file))

                    item_handled = True
                    break

                except PermissionError:
                    pass

            if item_handled:
                if "faztoken_bundle" in game_id:
                    self.faztokens += 10
                elif "faztoken" in game_id:
                    self.faztokens += 1

                if item is not None and not pack:
                    self.items_handled.append(item)
                elif item is not None and pack:
                    self.pack_items_handled.append(game_id)

    def set_goal_targets(self):
        match self.goal_conditions["FNaFP1"]:
            case "main_nights":
                self.goal_target["FNaFP1"] = 5
            case "all_nights":
                self.goal_target["FNaFP1"] = 6
            case "max_mode":
                self.goal_target["FNaFP1"] = 1
            case "everything":
                self.goal_target["FNaFP1"] = 7
            case "none":
                self.games_goaled["FNaFP1"] = True

        match self.goal_conditions["FNaFP2"]:
            case "main_nights":
                self.goal_target["FNaFP2"] = 5
            case "all_nights":
                self.goal_target["FNaFP2"] = 6
            case "all_challenges":
                self.goal_target["FNaFP2"] = 9
            case "max_mode":
                self.goal_target["FNaFP2"] = 1
            case "everything":
                self.goal_target["FNaFP2"] = 16
            case "none":
                self.games_goaled["FNaFP2"] = True

        match self.goal_conditions["FNaFP3"]:
            case "main_nights":
                self.goal_target["FNaFP3"] = 5
            case "main_aggressive_nights":
                self.goal_target["FNaFP3"] = 5
            case "all_nights":
                self.goal_target["FNaFP3"] = 6
            case "max_mode":
                self.goal_target["FNaFP3"] = 1
            case "everything":
                self.goal_target["FNaFP3"] = 12
            case "none":
                self.games_goaled["FNaFP3"] = True

        match self.goal_conditions["FNaFP4"]:
            case "main_nights":
                self.goal_target["FNaFP4"] = 5
            case "all_nights":
                self.goal_target["FNaFP4"] = 7
            case "all_challenges":
                self.goal_target["FNaFP4"] = 8
            case "night_8":
                self.goal_target["FNaFP4"] = 1
            case "max_mode":
                self.goal_target["FNaFP4"] = 1
            case "everything":
                self.goal_target["FNaFP4"] = 17
            case "none":
                self.games_goaled["FNaFP4"] = True

        match self.goal_conditions["FNaFPSL"]:
            case "main_nights":
                self.goal_target["FNaFPSL"] = 5
            case "all_nights":
                self.goal_target["FNaFPSL"] = 6
            case "none":
                self.games_goaled["FNaFPSL"] = True

    def resync(self, game: str):
        for item in self.items_received:
            item_name = self.item_names.lookup_in_game(item.item, "Five Nights at Freddy's Pentalogy")
            if (item_name in game_items[game] or "Global" in item_name) and item_table[item_name].classification in [ItemClassification.progression, ItemClassification.useful]:
                if "pack" not in item_table[item_name].game_id:
                    self.update_save(f"{game}_AP", item_table[item_name].game_id)
                else:
                    self.add_pack_content(game, item_name)

    def read_save(self, file) -> List[str] | None:
        try:
            with open(f"{self.save_path}/{file}", 'r') as fr:
                save = [line.rstrip() for line in fr.readlines()]
            return save
        except (PermissionError, FileNotFoundError):
            return None

    def load_save(self):
        if not os.path.exists(f"{self.save_path}/FNaFPLauncher"):
            self.reset_all()
            return

        save = self.read_save("FNaFPLauncher")

        try:
            if self.seed_id not in save[1]:
                self.reset_all()
                return
        except IndexError:
            self.reset_all()
            return

        for line in save:
            if "dl_progress" in line:
                self.dl_progress = int(line.split('=')[1])

    def reset_all(self):
        self.reset_game("FNaFPLauncher")
        for game in self.games_in_world:
            self.reset_game(game)

    def reset_game(self, game, unlock=False):
        save_ap = list(base_saves[game])

        save = save_ap[0]

        if "Launcher" in game:
            if "based_on_pool" not in self.shop_price:
                save = "\n".join(["[launcher]", f"seed={self.seed_id}", f"price={self.shop_price}", f"totalfaztoken={self.total_faztoken}"])
            else:
                save = "\n".join(["[launcher]",
                                  f"seed={self.seed_id}",
                                  f"price={self.shop_price}",
                                  f"totalfaztoken={self.total_faztoken}",
                                  f"onetimelow={math.ceil(self.total_faztoken * 0.02)}",
                                  f"onetimehigh={math.floor(self.total_faztoken * 0.1)}",
                                  f"permnormal={int(round(self.total_faztoken * 0.2, 0))}",
                                  f"permhigh={math.floor(self.total_faztoken * 0.3)}",
                                  f"permveryhigh={math.floor(self.total_faztoken * 0.35)}"])

        if game in self.loresanity_enabled:
            save_ap.append("loresanity=1")

        if "SL" in game and self.easy_ennard:
            save_ap.append("easyennard=1")

        if not unlock:
            while True:
                try:
                    with open(f"{self.save_path}/{game}_AP", 'w') as f:
                        f.write("\n".join(save_ap))
                    break
                except PermissionError:
                    pass

        while True:
            try:
                with open(f"{self.save_path}/{game}", 'w') as f:
                    f.write(f"{save}\n")
                break
            except PermissionError:
                pass

def get_patch(game: str):
    import pkgutil
    return pkgutil.get_data(__name__, f"/patch/{game}ap.bsdiff")

def start_launcher():
    if platform.system() == "Windows":
        try:
            import os
            os.startfile(os.path.join(os.getcwd(), "FNaF Pentalogy/FNaF-Pentalogy-Launcher.exe"))
        except FileNotFoundError:
            logger.error("Couldn't launch the FNaF Pentalogy AP Launcher, are you sure you installed it to Archipelago/FNaF Pentalogy?")

def main():
    Utils.init_logging("FNaFPClient", exception_logger="Client")

    async def _main():
        ctx = FNaFPContext(None, None)
        ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")

        if gui_enabled:
            ctx.run_gui()
        ctx.run_cli()

        await ctx.exit_event.wait()
        await ctx.shutdown()

    import colorama
    colorama.just_fix_windows_console()

    asyncio.run(_main())
    colorama.deinit()

if __name__ == "__main__":
    parser = get_base_parser(description="FNaF Pentalogy Client")
    args = parser.parse_args()
    main()