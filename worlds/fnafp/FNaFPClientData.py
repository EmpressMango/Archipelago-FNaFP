from random import choice

base_saves = {
    "FNaFP1" : ["[freddy]"],

    "FNaFP2" : ["[freddy2]"],

    "FNaFP3" : ["[freddy3]"],

    "FNaFP4" : ["[freddy4]"],

    "FNaFPSL": ["[sl]"],

    "FNaFPLauncher": ["[launcher_ap]"]
}

def get_deathlink_msg(player: str, scarer: str) :
    special_message = {
        "Freddy": [
            f"{player} received a Special Strike from Freddy.",
            f"{player} wasn't ready for Freddy.",
            f"{player} broke rule 4... gross..."
        ],
        "Bonnie": [
            f"{player} found out the hard way that Bonnie doesn't abide by the rules of time, space or physics."
            f"Bonnie flew straight into {player}'s Office.",
            f"{player} forgot it was guard season and not rabbit season."
        ],
        "Chica": [
            f"{player} tried to steal Chica's Pizza",
            f"{player} called Chica a duck",
            f"{player} somehow ate a plastic cupcake and made Chica mad.",
        ],
        "Foxy": [
            f"{player} couldn't protect their booty (treasure) from Foxy.",
            f"{player} thought for sure that Foxy was a good guy.",
            f"Foxy was too quick for {player} to handle.",
        ],
        "Golden Freddy": [
            f"{player} figured out Golden Freddy's identity.",
            f"{player} tried to get more info about the Bite 87.",
            f"{player} got a heart attack from a jpeg."
        ],
        "Toy Freddy": [
            f"{player} got killed by an epic gamer.",
            f"Toy Freddy gave {player} the death stare."
            f"{player} didn't give Toy Freddy his soft drink."
        ],
        "Toy Bonnie": [
            f"Toy Bonnie finally figured out that {player} wasn't just Freddy",
            f"{player}'s music box probably would have ran out anyway even if he survived Toy Bonnie.",
            f"{player} called Toy Bonnie a chipmunk."
        ],
        "Toy Chica": [
            f"{player} forgot they had a spare Freddy head to trick Toy Chica.",
            f"{player} probably expected to get a weird death link message.",
            f"{player} was killed by William Afton."
        ],
        "Mangle": [
            f"{player} was mangled by Mangle.",
            f"{player} was taken apart and put back together by Mangle.",
            f"Mangle shuffled {player}'s limbs around like they were a Rubik's cube."
        ],
        "Marionette": [
            f"{player}'s strings were cut by the Marionette.",
            f"{player} turned off the music and died from it.",
            f"Their life seconds numbering, Tick, tock, tick, tock, It stopped short, Never to go again, When {player} died."
        ],
        "Withered Freddy": [
            f"{player} wasn't fready for Reddy.",
            f"{player} got hit with the ESC Key.",
            f"{player} was too slow to put on the mask"
        ],
        "Withered Bonnie": [
            f"{player} lost the 50% chance to Unscrew 2.",
            f"{player} is facing the consequences of this failure.",
            f"{player} got Bonnie punched.",
        ],
        # "Withered Chica": [
        #     f"{player}",
        # ],
        "Withered Foxy": [
            f"Foxy showed everyone that {player} be the nightguard.",
            f"{player} installed the wrong 1/1000 chance of a Foxy jumpscare mod. (This one actually kills)",
            f"Let's be real, {player} probably let BB in..."
        ],
        # "Withered Golden Freddy": [
        #     f"{player} look! Golden Freddy has an actually animated jumpscare!",
        #     f"{player} ",
        # ],
        "Springtrap": [
            f"{player} gave a kebab to the wrong Dave.",
            f"{player} will not come back like Springtrap.",
            f"{player} has sprung the trap."
        ],
        "Nightmare Freddy": [
            f"{player} got hit by Freddle Fury.",
            f"{player} had a bad dream, but they couldn't wake up.",
            f"{player} must have liked the noise of the Freddles."
        ],
        "Nightmare Bonnie": [
            f"{player} didn't give Nightmare Bonnie the WiFi password.",
            f"It wasn't Nightmare Bonnie who did the bite, but he did get {player}.",
            f"{player} didn't hear Nightmare Bonnie breathing."
        ],
        "Nightmare Chica": [
            f"{player} was sure the first night is never really that bad in any of the games.",
            f"Nightmare chica made a killer sandwich for {player}!",
            f"Let's hope {player}'s ears are intact after this."
        ],
        "Nightmare Cupcake": [
            f"{player} got jumpscared by... a cupcake?.",
            f"{player}: Cupcake?! A cup-? Cupcake jumpscare?!",
            f"{player} died to the deadliest animatronic... the cupcake."
        ],
        # "Nightmare Foxy": [
        #     f"{player} .",
        # ],
        "Nightmare Fredbear": [
            f"{player} got bite of 87'd!",
            f"{player} was taken apart and put back together by Nightmare Fredbear.",
            f"Ferdinand von Bernard would never have done that to {player}!"
        ],
        "Nightmare": [
            f"{player} just wanted to see the cool jpeg jumpscare.",
            f"{player} Broke Their Mind.",
            f"{player} fell for the fake laughs."
        ],
        "Plushtrap": [
            f"{player} wasn't a fan of the fun time with Plushtrap.",
            f"{player} was chased to death.",
            f"{player} tried to get a free ticket to 2AM, but failed."
        ],
        "Nightmare BB": [
            f"{player} is helping Nightmare BB count his teeth.",
            f"{player} wasn't a fan of the fun time with Nightmare BB.",
            f"{player} couldn't flash Nightmare BB in time."
        ],
        # "Bidybab": [
        #     f"{player} couldn't hold a door shut.",
        #     f"{player} isn't good at Hide n Seek."
        # ],
        "Ballora": [
            f"{player} found out why it's not the best idea to play FNaF games without headphones.",
            f"{player} couldn't handle Ballora's dance lessons.",
            f"{player} has worse hearing than a purple corpse."
        ],
        "Funtime Freddy": [
            f"Funtime Freddy found the birthday boy! It was {player}!",
            f"{player} wasn't ready for round 2.",
            f"Funtime Freddy didn't even need Bonbon to kill {player}."
        ],
        # "Bonbon": [
        #     f"{player}",
        # ],
        "Funtime Foxy": [
            f"{player}'s ran into Funtime Foxy before their showtime.",
            f"Things would be a lot worse for {player} if they were playing UCN."
        ],
        # "Minireena": [
            #     f"{player}",
            # ],
        "Faceless Ennard": [
            f"{player} just couldn't face Ennard in the private room.",
            f"{player} couldn't follow instructions.",
            f"{player} couldn't find the scooping room."
        ],
        "Ennard": [
            f"{player} is slowly turning purple.",
            f"{player} got a new Friend Inside Them.",
            f"{player} shouldn't have gone to the private room."
        ]
    }

    try:
        return choice(special_message[scarer])
    except KeyError:
        pass

    return f"{player} got jumpscared by {scarer}."

goals_completed = {
    "FNaFP1" : "fnaf1goaled",
    "FNaFP2" : "fnaf2goaled",
    "FNaFP3" : "fnaf3goaled",
    "FNaFP4" : "fnaf4goaled",
    "FNaFPSL" : "fnafslgoaled",
}