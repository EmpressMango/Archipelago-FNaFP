from BaseClasses import Item, ItemClassification
from typing import Dict, Set, NamedTuple, Optional
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from . import FNaFPWorld

class FNaFPItem(Item):
    game: str = "Five Nights at Freddy's Pentalogy"

class ItemData(NamedTuple):
    code: Optional[int] = None
    classification: ItemClassification = ItemClassification
    game_id: str = ""

item_table = {
# Game Unlocks
    "FNaF1 Unlock": ItemData(100, ItemClassification.progression, "fnaf1unlock"),
    "FNaF2 Unlock": ItemData(101, ItemClassification.progression, "fnaf2unlock"),
    "FNaF3 Unlock": ItemData(102, ItemClassification.progression, "fnaf3unlock"),
    "FNaF4 Unlock": ItemData(103, ItemClassification.progression, "fnaf4unlock"),
    "FNaFSL Unlock": ItemData(104, ItemClassification.progression, "fnafSLunlock"),
#     "FNaFSLC Unlock": ItemData(105, ItemClassification.progression, "fnafSLCunlock"),

# Night Unlocks
    "Night 1 Unlock (FNaF1)": ItemData(106, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (FNaF1)": ItemData(107, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (FNaF1)": ItemData(108, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (FNaF1)": ItemData(109, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (FNaF1)": ItemData(110, ItemClassification.progression, "night5unlock"),
    "Night 6 Unlock (FNaF1)": ItemData(111, ItemClassification.progression, "night6unlock"),
    "Custom Night Unlock (FNaF1)": ItemData(112, ItemClassification.progression, "customnightunlock"),
#    "Progressive Night (FNaF1)": ItemData(113, ItemClassification.progression, "-"),

    "Night 1 Unlock (FNaF2)": ItemData(114, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (FNaF2)": ItemData(115, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (FNaF2)": ItemData(116, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (FNaF2)": ItemData(117, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (FNaF2)": ItemData(118, ItemClassification.progression, "night5unlock"),
    "Night 6 Unlock (FNaF2)": ItemData(119, ItemClassification.progression, "night6unlock"),
    "Custom Night Unlock (FNaF2)": ItemData(120, ItemClassification.progression, "customnightunlock"),
#    "Progressive Night (FNaF2)": ItemData(121, ItemClassification.progression, "-"),

    "Night 1 Unlock (FNaF3)": ItemData(122, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (FNaF3)": ItemData(123, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (FNaF3)": ItemData(124, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (FNaF3)": ItemData(125, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (FNaF3)": ItemData(126, ItemClassification.progression, "night5unlock"),
    "Night 6 Unlock (FNaF3)": ItemData(127, ItemClassification.progression, "night6unlock"),
    "Aggressive Unlock (FNaF3)": ItemData(128, ItemClassification.progression, "customnightunlock"),
#    "Progressive Night (FNaF3)": ItemData(129, ItemClassification.progression, "-"),

    "Night 1 Unlock (FNaF4)": ItemData(130, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (FNaF4)": ItemData(131, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (FNaF4)": ItemData(132, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (FNaF4)": ItemData(133, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (FNaF4)": ItemData(134, ItemClassification.progression, "night5unlock"),
    "Night 6 Unlock (FNaF4)": ItemData(135, ItemClassification.progression, "night6unlock"),
    "Night 7 Unlock (FNaF4)": ItemData(136, ItemClassification.progression, "night7unlock"),
    "Night 8 Unlock (FNaF4)": ItemData(137, ItemClassification.progression, "night8unlock"),
#    "Progressive Night (FNaF4)": ItemData(138, ItemClassification.progression, "-"),

    "Night 1 Unlock (FNaFSL)": ItemData(139, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (FNaFSL)": ItemData(140, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (FNaFSL)": ItemData(141, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (FNaFSL)": ItemData(142, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (FNaFSL)": ItemData(143, ItemClassification.progression, "night5unlock"),
    "Ennard Night Unlock (FNaFSL)": ItemData(144, ItemClassification.progression, "night6unlock"),
#    "Progressive Night (FNaFSL)": ItemData(145, ItemClassification.progression, "-"),

    "Night 1 Unlock (Global)": ItemData(146, ItemClassification.progression, "night1unlock"),
    "Night 2 Unlock (Global)": ItemData(147, ItemClassification.progression, "night2unlock"),
    "Night 3 Unlock (Global)": ItemData(148, ItemClassification.progression, "night3unlock"),
    "Night 4 Unlock (Global)": ItemData(149, ItemClassification.progression, "night4unlock"),
    "Night 5 Unlock (Global)": ItemData(150, ItemClassification.progression, "night5unlock"),
    "Night 6 Unlock (Global)": ItemData(151, ItemClassification.progression, "night6unlock"),
    "Night 7 Unlock (Global)": ItemData(152, ItemClassification.progression, "night7unlock"),
    "Night 8 Unlock (Global)": ItemData(153, ItemClassification.progression, "night8unlock"),
    "Custom Night Unlock (Global)": ItemData(154, ItemClassification.progression, "customnightunlock"),
    "Extras Unlock (Global)": ItemData(155, ItemClassification.progression, "extrasunlock"),
#    "Progressive Night (Global)": ItemData(156, ItemClassification.progression, "-"),

# Common Unlocks (Pick if randomized or not)
    "Left Door (FNaF1)": ItemData(157, ItemClassification.progression, "leftdoorunlocked"),
    "Right Door (FNaF1)": ItemData(158, ItemClassification.progression, "rightdoorunlocked"),
    "Left Light (FNaF1)": ItemData(159, ItemClassification.progression_skip_balancing, "leftlightunlocked"),
    "Right Light (FNaF1)": ItemData(160, ItemClassification.progression_skip_balancing, "rightlightunlocked"),

    "Flashlight (FNaF2)": ItemData(161, ItemClassification.progression, "flashlight"),
    "Mask (FNaF2)": ItemData(162, ItemClassification.progression, "mask"),
    "Left Vent Light (FNaF2)": ItemData(163, ItemClassification.progression, "ventlightl"),
    "Right Vent Light (FNaF2)": ItemData(164, ItemClassification.progression_skip_balancing, "ventlightr"),

    "Extras Unlock (FNaF3)": ItemData(165, ItemClassification.progression, "extrasunlock"),
    "System Restart: Audio Devices (FNaF3)": ItemData(166, ItemClassification.progression, "audiodevices"),
    "System Restart: Camera System (FNaF3)": ItemData(167, ItemClassification.progression, "videodevices"),
    "System Restart: Ventilation (FNaF3)": ItemData(168, ItemClassification.progression, "ventilation"),
    "System Restart: Reboot All (FNaF3)": ItemData(169, ItemClassification.progression, "rebootall"),
    "Vent Seal (FNaF3)": ItemData(170, ItemClassification.progression, "ventseal"),
    "Audio Lure (FNaF3)": ItemData(171, ItemClassification.progression, "audiolure"),
# Only Include if Good ending is part of the goal
    "Balloon Platforms (FNaF3)": ItemData(172, ItemClassification.progression, "balloonplat"),
    "Happiest Cake (FNaF3)": ItemData(173, ItemClassification.progression, "cake"),
    "Unlock BBs Air Adventure (FNaF3)": ItemData(174, ItemClassification.progression, "bbgame"),
    "Unlock Mangle's Quest (FNaF3)": ItemData(175, ItemClassification.progression, "manglegame"),
    "Unlock Chica's Party (FNaF3)": ItemData(176, ItemClassification.progression, "tchicagame"),
    "Unlock Stage 01 (FNaF3)": ItemData(177, ItemClassification.progression, "stage01game"),
    "Unlock Shadow Stage 01 (FNaF3)": ItemData(178, ItemClassification.progression, "shadowbonniegame"),
    "Unlock Happiest Day (FNaF3)": ItemData(179, ItemClassification.progression, "happiestdaygame"),

    "Flashlight (FNaF4)": ItemData(180, ItemClassification.progression, "flashlight"),
    "Left Door (FNaF4)": ItemData(181, ItemClassification.progression, "leftdoorunlock"),
    "Right Door (FNaF4)": ItemData(182, ItemClassification.progression, "rightdoorunlock"),
    "Closet Door (FNaF4)": ItemData(183, ItemClassification.progression, "closetdoorunlock"),
    "Extras Unlock (FNaF4)": ItemData(184, ItemClassification.progression, "extrasunlock"),

    "Keycard (FNaFSL)": ItemData(185, ItemClassification.progression, "keycard"),
    "Extras Unlock (FNaFSL)": ItemData(186, ItemClassification.progression, "extrasunlock"),

# Include "Custom Night"?
    "Custom Night: Freddy Unlock (FNaF1)": ItemData(187, ItemClassification.progression, "freddycustomunlocked"),
    "Custom Night: Bonnie Unlock (FNaF1)": ItemData(188, ItemClassification.progression, "bonniecustomunlocked"),
    "Custom Night: Chica Unlock (FNaF1)": ItemData(189, ItemClassification.progression, "chicacustomunlocked"),
    "Custom Night: Foxy Unlock (FNaF1)": ItemData(190, ItemClassification.progression, "foxycustomunlocked"),

    "Unlock Challenge: 20/20/20/20 (FNaF2)": ItemData(191, ItemClassification.progression, "CNC1"),
    "Unlock Challenge: New & Shiny (FNaF2)": ItemData(192, ItemClassification.progression, "CNC2"),
    "Unlock Challenge: Double Trouble (FNaF2)": ItemData(193, ItemClassification.progression, "CNC3"),
    "Unlock Challenge: Night of Misfits (FNaF2)": ItemData(194, ItemClassification.progression, "CNC4"),
    "Unlock Challenge: Foxy Foxy (FNaF2)": ItemData(195, ItemClassification.progression, "CNC5"),
    "Unlock Challenge: Ladies Night (FNaF2)": ItemData(196, ItemClassification.progression, "CNC6"),
    "Unlock Challenge: Freddy's Circus (FNaF2)": ItemData(197, ItemClassification.progression, "CNC7"),
    "Unlock Challenge: Cupcake Challenge (FNaF2)": ItemData(198, ItemClassification.progression, "CNC8"),
    "Unlock Challenge: Fazbear Fever (FNaF2)": ItemData(199, ItemClassification.progression, "CNC9"),
    "Unlock Challenge: Golden Freddy (FNaF2)": ItemData(200, ItemClassification.progression, "CNC10"),

# Camersanity
    "Cam 1A (FNaF1)": ItemData(201, ItemClassification.progression, "cam1aunlocked"),
    "Cam 1B (FNaF1)": ItemData(202, ItemClassification.progression, "cam1bunlocked"),
    "Cam 1C (FNaF1)": ItemData(203, ItemClassification.progression, "cam1cunlocked"),
    "Cam 2A (FNaF1)": ItemData(204, ItemClassification.progression, "cam2aunlocked"),
    "Cam 2B (FNaF1)": ItemData(205, ItemClassification.progression, "cam2bunlocked"),
    "Cam 3 (FNaF1)": ItemData(206, ItemClassification.progression, "cam3unlocked"),
    "Cam 4A (FNaF1)": ItemData(207, ItemClassification.progression, "cam4aunlocked"),
    "Cam 4B (FNaF1)": ItemData(208, ItemClassification.progression, "cam4bunlocked"),
    "Cam 5 (FNaF1)": ItemData(209, ItemClassification.progression, "cam5unlocked"),
    "Cam 6 (FNaF1)": ItemData(210, ItemClassification.progression, "cam6unlocked"),
    "Cam 7 (FNaF1)": ItemData(211, ItemClassification.progression, "cam7unlocked"),

    "Cam 01 (FNaF2)": ItemData(212, ItemClassification.progression, "cam01unlock"),
    "Cam 02 (FNaF2)": ItemData(213, ItemClassification.progression, "cam02unlock"),
    "Cam 03 (FNaF2)": ItemData(214, ItemClassification.progression, "cam03unlock"),
    "Cam 04 (FNaF2)": ItemData(215, ItemClassification.progression, "cam04unlock"),
    "Cam 05 (FNaF2)": ItemData(216, ItemClassification.progression, "cam05unlock"),
    "Cam 06 (FNaF2)": ItemData(217, ItemClassification.progression, "cam06unlock"),
    "Cam 07 (FNaF2)": ItemData(218, ItemClassification.progression, "cam07unlock"),
    "Cam 08 (FNaF2)": ItemData(219, ItemClassification.progression, "cam08unlock"),
    "Cam 09 (FNaF2)": ItemData(220, ItemClassification.progression, "cam09unlock"),
    "Cam 10 (FNaF2)": ItemData(221, ItemClassification.progression, "cam10unlock"),
    "Cam 11 (FNaF2)": ItemData(222, ItemClassification.progression, "cam11unlock"),
    "Cam 12 (FNaF2)": ItemData(223, ItemClassification.progression, "cam12unlock"),

    "Cam 01 (FNaF3)": ItemData(224, ItemClassification.progression, "cam01unlock"),
    "Cam 02 (FNaF3)": ItemData(225, ItemClassification.progression, "cam02unlock"),
    "Cam 03 (FNaF3)": ItemData(226, ItemClassification.progression, "cam03unlock"),
    "Cam 04 (FNaF3)": ItemData(227, ItemClassification.progression, "cam04unlock"),
    "Cam 05 (FNaF3)": ItemData(228, ItemClassification.progression, "cam05unlock"),
    "Cam 06 (FNaF3)": ItemData(229, ItemClassification.progression, "cam06unlock"),
    "Cam 07 (FNaF3)": ItemData(230, ItemClassification.progression, "cam07unlock"),
    "Cam 08 (FNaF3)": ItemData(231, ItemClassification.progression, "cam08unlock"),
    "Cam 09 (FNaF3)": ItemData(232, ItemClassification.progression, "cam09unlock"),
    "Cam 10 (FNaF3)": ItemData(233, ItemClassification.progression, "cam10unlock"),
    "Cam 11 (FNaF3)": ItemData(234, ItemClassification.progression, "cam11unlock"),
    "Cam 12 (FNaF3)": ItemData(235, ItemClassification.progression, "cam12unlock"),
    "Cam 13 (FNaF3)": ItemData(236, ItemClassification.progression, "cam13unlock"),
    "Cam 14 (FNaF3)": ItemData(237, ItemClassification.progression, "cam14unlock"),
    "Cam 15 (FNaF3)": ItemData(238, ItemClassification.progression, "cam15unlock"),

#    "Cam 01 (FNaFSLC)": ItemData(239, ItemClassification.progression, "-"),
#    "Cam 02 (FNaFSLC)": ItemData(240, ItemClassification.progression, "-"),
#    "Cam 03 (FNaFSLC)": ItemData(241, ItemClassification.progression, "-"),
#    "Cam 04 (FNaFSLC)": ItemData(242, ItemClassification.progression, "-"),
#    "Cam 05 (FNaFSLC)": ItemData(243, ItemClassification.progression, "-"),
#    "Cam 06 (FNaFSLC)": ItemData(244, ItemClassification.progression, "-"),
#    "Cam 07 (FNaFSLC)": ItemData(245, ItemClassification.progression, "-"),

# Item Packs
    "Camera Pack (FNaF1)": ItemData(239, ItemClassification.progression, "pack"),
    "Camera Pack (FNaF2)": ItemData(240, ItemClassification.progression, "pack"),
    "Camera Pack (FNaF3)": ItemData(241, ItemClassification.progression, "pack"),
    #    "Camera Pack (FNaFSL)": ItemData(242, ItemClassification.progression, "-"),
    "Utility Pack (FNaF1)": ItemData(243, ItemClassification.progression, "pack"),
    "Utility Pack (FNaF2)": ItemData(244, ItemClassification.progression, "pack"),
    "Utility Pack (FNaF3)": ItemData(245, ItemClassification.progression, "pack"),
    "Utility Pack (FNaF4)": ItemData(246, ItemClassification.progression, "pack"),
#    "Utility Pack (FNaFSL)": ItemData(247, ItemClassification.progression, "-"),
#    "Night Pack (FNaF1)": ItemData(248, ItemClassification.progression, "-"),
#    "Night Pack (FNaF2)": ItemData(249, ItemClassification.progression, "-"),
#    "Night Pack (FNaF3)": ItemData(250, ItemClassification.progression, "-"),
#    "Night Pack (FNaF4)": ItemData(251, ItemClassification.progression, "-"),
#    "Night Pack (FNaFSL)": ItemData(252, ItemClassification.progression, "-"),

# Filler items
    "Faztoken": ItemData(253, ItemClassification.filler, "faztoken"),
    "Faztoken Bundle": ItemData(254, ItemClassification.filler, "faztoken_bundle"),
    "Remnant": ItemData(255, ItemClassification.filler, "-"),
    "Five Laps at Freddy's Unlock": ItemData(256, ItemClassification.filler, "-"),
    "The Mimic": ItemData(257, ItemClassification.filler, "-"),
    "Fazgoo": ItemData(258, ItemClassification.filler, "-"),
    "Sparky Custom Night Unlock (FNaF1)": ItemData(259, ItemClassification.filler, "-"),
    "Purple Guy Animatronic (FNaF2)": ItemData(260, ItemClassification.filler, "-"),
    "The Box (FNaF4)": ItemData(261, ItemClassification.filler, "-"),
    "Breadbear's Challenge Unlock (Dayshift at Freddy's)": ItemData(262, ItemClassification.filler, "-"),
    "Connection Terminated (FFPS)": ItemData(263, ItemClassification.filler, "-"),
    "Mr. Hippo Fridge Magnet (FNaFSB)": ItemData(264, ItemClassification.filler, "-"),
    "IT'S ME": ItemData(265, ItemClassification.filler, "-"),
    "Dancing Shadow Freddy (FNaFW)": ItemData(266, ItemClassification.filler, "-"),
    "Fun With Nightmare JJ Unlock (FNaF4)": ItemData(267, ItemClassification.filler, "-"),
    "Auto Cheese (FNaFW)": ItemData(268, ItemClassification.filler, "-"),
    "Bonus Immortal and the Restless Episode (FNaFSL)": ItemData(269, ItemClassification.filler, "-"),
    "Exotic Butters (FNaFSL)": ItemData(270, ItemClassification.filler, "-"),
    "AA Batteries (FNaF2)": ItemData(271, ItemClassification.filler, "-"),
    "Phantom Bonnie Unlock (FNaF3)": ItemData(272, ItemClassification.filler, "-"),
    "Salvage Night Unlock (FNaF3)": ItemData(273, ItemClassification.filler, "-"),
    "Feddy Unlock (FNaFP)": ItemData(274, ItemClassification.filler, "-"),
    "Markiplier Unlock (FNaFKING)": ItemData(275, ItemClassification.filler, "-"),
    "Freddy Slippers (FNaF x Fortnite)": ItemData(276, ItemClassification.filler, "-"),
    "Flashlight Unlock (FNaF3)": ItemData(277, ItemClassification.filler, "-"),
    "The Curse of Dreadbear (FNaFHW)": ItemData(278, ItemClassification.filler, "-"),
    "Fazbear Entertainment Lawsuit (FFPS)": ItemData(279, ItemClassification.filler, "-"),
    "Flashlight Night Unlock (FNaF2)": ItemData(280, ItemClassification.filler, "-"),
    "Showtime Unlock (FNaFHW)": ItemData(281, ItemClassification.filler, "-"),
    "Freddy in Space Unlock": ItemData(282, ItemClassification.filler, "-"),
    "Crying Child's Name (FNaF4)": ItemData(283, ItemClassification.filler, "-")
}

game_unlocks = {name: data.game_id for name, data in item_table.items() if "fnaf" in data.game_id}
global_nights = {name: data.game_id for name, data in item_table.items() if "Global" in name}

game_items = {
    "FNaFP1" : [name for name, data in item_table.items() if "FNaF1" in name and data.classification != ItemClassification.filler],
    "FNaFP2" : [name for name, data in item_table.items() if "FNaF2" in name and data.classification != ItemClassification.filler],
    "FNaFP3" : [name for name, data in item_table.items() if "FNaF3" in name and data.classification != ItemClassification.filler],
    "FNaFP4" : [name for name, data in item_table.items() if "FNaF4" in name and data.classification != ItemClassification.filler],
    "FNaFPSL" : [name for name, data in item_table.items() if "FNaFSL" in name and data.classification != ItemClassification.filler]
}
filler_itemlist = [name for name, data in item_table.items() if data.classification == ItemClassification.filler and ("Faztoken" or "Faztoken Bundle") not in name]

system_items = {
    "FNaFP1":  ["Left Door (FNaF1)",
                "Right Door (FNaF1)",
                "Left Light (FNaF1)",
                "Right Light (FNaF1)"],

    "FNaFP2": ["Flashlight (FNaF2)",
               "Mask (FNaF2)",
               "Left Vent Light (FNaF2)",
               "Right Vent Light (FNaF2)"],

    "FNaFP3": ["System Restart: Audio Devices (FNaF3)",
               "System Restart: Camera System (FNaF3)",
               "System Restart: Ventilation (FNaF3)",
               "System Restart: Reboot All (FNaF3)",
               "Vent Seal (FNaF3)",
               "Audio Lure (FNaF3)"],

    "FNaFP4": ["Flashlight (FNaF4)",
               "Closet Door (FNaF4)",
               "Left Door (FNaF4)",
               "Right Door (FNaF4)"]
}

extras_items = {
    "FNaFP1":  ["Custom Night Unlock (FNaF1)",
                "Custom Night: Freddy Unlock (FNaF1)",
                "Custom Night: Bonnie Unlock (FNaF1)",
                "Custom Night: Chica Unlock (FNaF1)",
                "Custom Night: Foxy Unlock (FNaF1)"],

    "FNaFP2": ["Custom Night Unlock (FNaF2)",
               "Unlock Challenge: 20/20/20/20 (FNaF2)",
               "Unlock Challenge: New & Shiny (FNaF2)",
               "Unlock Challenge: Double Trouble (FNaF2)",
               "Unlock Challenge: Night of Misfits (FNaF2)",
               "Unlock Challenge: Foxy Foxy (FNaF2)",
               "Unlock Challenge: Ladies Night (FNaF2)",
               "Unlock Challenge: Freddy's Circus (FNaF2)",
               "Unlock Challenge: Cupcake Challenge (FNaF2)",
               "Unlock Challenge: Fazbear Fever (FNaF2)",
               "Unlock Challenge: Golden Freddy (FNaF2)"],

    "FNaFP3": ["Aggressive Unlock (FNaF3)",
               "Extras Unlock (FNaF3)"],

    "FNaFP4": ["Extras Unlock (FNaF4)",
               "Night 7 Unlock (FNaF4)",
               "Night 8 Unlock (FNaF4)"]
}

good_ending_items = [
    "Balloon Platforms (FNaF3)",
    "Happiest Cake (FNaF3)",
    "Unlock BBs Air Adventure (FNaF3)",
    "Unlock Mangle's Quest (FNaF3)",
    "Unlock Chica's Party (FNaF3)",
    "Unlock Stage 01 (FNaF3)",
    "Unlock Shadow Stage 01 (FNaF3)",
    "Unlock Happiest Day (FNaF3)",
]
