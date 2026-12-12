"""Castle level one as a room graph.

Transliterated from phases/castle/first/level_one_coordinates.py: every reachable
grid cell becomes a Room, "HOLDER" filler cells are dropped, and [row][col] links
become named exits. Enemy ids and battle_chance values are preserved unchanged.

Transition rooms (where each one leads is defined in phases/world.py):
  castle_exit   -> 'BACK'           (was 'BACK_TO_BRIDGE')
  west_upstairs -> 'UPSTAIRS_WEST'  (was 'GO_UPSTAIRS' at col < 4)
  east_upstairs -> 'UPSTAIRS_EAST'  (was 'GO_UPSTAIRS' at col >= 4)"""

from navigation.models import Encounter, Gate, Phase, Room

GOBLIN = [2]
GUARD = [4]
SORCERER = [5]
WARLOCK = [6]
GIANT_WHARG = [11]

GOING_UP = ['You head up to the second floor of the Castle...\n']


def build_level_one() -> Phase:
	# Gate variants (were the grid's alt_pathway blocks).
	stair_key_room_open = Room(
		id='stair_key_room_open',
		description=['You already picked up the stair key. Go find some a stairway up.\n'],
		exits={'east': 'dark_fork'},
		on_first_enter=[''],
		first_token='STAIR_KEY',
	)
	master_weapon_room_open = Room(
		id='master_weapon_room_open',
		description=['You already picked up your master weapon. And there\'s no way to turn off the light.\nGo find a way upstairs.\n'],
		exits={'east': 'glow_approach'},
		on_first_enter=[''],
		first_token='MASTER_WEAPON',
	)
	west_stairs_open = Room(
		id='west_stairs_open',
		description=[
			'The stairway is open!\n',
			'You can go North to the next level\n',
			'Or you can go South to what looks like a basement.\n',
			'Or you can head East back towards a fork in the path.\n',
			'What will you do?\n',
		],
		exits={'north': 'west_upstairs', 'south': 'helmet_room', 'east': 'west_hall'},
		on_first_enter=[
			'You insert your jeweled key and step back.\n',
			'The iron gate lowers, revealing the stairs to the next level!\n',
		],
		first_token='GO_UPSTAIRS',
	)
	east_stairs_open = Room(
		id='east_stairs_open',
		description=[
			'The stairway is open!\n',
			'You can go North to the next level\n',
			'Or you can go West towards the entrance.\n',
			'East leads to a corner of this open area.\n',
			'What will you do?\n',
		],
		exits={'west': 'north_turn', 'north': 'east_upstairs', 'east': 'east_corner'},
		on_first_enter=[
			'You insert your jeweled key and step back.\n',
			'The iron gate lowers, revealing the stairs to the next level!\n'
			'What will you do?\n',
		],
		first_token='SECOND_UPSTAIRS',
	)
	helmet_room_open = Room(
		id='helmet_room_open',
		description=['You already picked up the helmet resting here. Go find a way upstairs.\n'],
		exits={'north': 'west_stairs'},
		on_first_enter=[''],
		first_token='LEVEL_TWO_HELMET_ARMOR',
	)

	rooms = {
		# --- Entrance and the way back out ---
		'entrance': Room(
			id='entrance',
			description=[
				'West leads to a turn.\n',
				'North leads to another turn.\n',
				'East leads to a long hallway with multiple enemies in the way...\n',
				'What will you do?\n',
			],
			exits={'west': 'west_turn', 'north': 'north_turn', 'south': 'castle_exit', 'east': 'east_hall'},
		),
		'castle_exit': Room(
			id='castle_exit',
			description=['You head back to the bridge\n'],
			transition='BACK',
		),

		# --- West wing ---
		'west_turn': Room(
			id='west_turn',
			description=[
				'North leads to a corner of the hallway you are in.\n',
				'Back East is the Castle Entrance.\n',
				'What will you do?\n',
			],
			exits={'north': 'west_corner', 'east': 'entrance'},
			encounter=Encounter(GOBLIN, 2),
		),
		'west_corner': Room(
			id='west_corner',
			description=[
				'West leads to a large open area that branches in two directions.\n',
				'South leads to a corner in the path.\n'
				'What will you do?\n',
			],
			exits={'west': 'west_hall', 'south': 'west_turn'},
		),
		'west_hall': Room(
			id='west_hall',
			description=[
				'To the West is the entrance to a staircase.\n',
				'To the North, you can a room in the distance.\n',
				'East heads towards the winding hallway from the entrance.\n',
				'What will you do?\n',
			],
			exits={'west': 'west_stairs', 'north': 'north_hall', 'east': 'west_corner'},
			encounter=Encounter(GOBLIN, 1),
		),
		'west_stairs': Room(
			id='west_stairs',
			description=[
				'To the north you see stairs to go up, but an iron gate blocks your way.\n',
				'You see a slot for a key, but you don\'t have the right one.\n',
				'Is this the only way up?\n',
				'Down South appears to be a basement.\n',
				'Back East is where you came from.\n',
				'What will you do?\n',
			],
			exits={'south': 'helmet_room', 'east': 'west_hall'},
			gate=Gate('STAIR_KEY', west_stairs_open),
		),
		'west_upstairs': Room(
			id='west_upstairs',
			description=GOING_UP,
			transition='UPSTAIRS_WEST',
		),
		'helmet_room': Room(
			id='helmet_room',
			description=[
				'You have a great helmet.\n',
				'Time to find your way upstairs.\n',
			],
			exits={'north': 'west_stairs'},
			encounter=Encounter(GUARD, 1),
			unlock={'value': 'LEVEL_TWO_HELMET_ARMOR', 'display': False},
			gate=Gate('LEVEL_TWO_HELMET_ARMOR', helmet_room_open),
		),
		'north_hall': Room(
			id='north_hall',
			description=[
				'To the North is a dark Hallway.\n',
				'Back South is heads towards the start of a staircase or the entrance.\n'
				'What will you do?\n',
			],
			exits={'north': 'dark_fork', 'south': 'west_hall'},
		),
		'dark_fork': Room(
			id='dark_fork',
			description=[
				'To the East is a dark room.\n',
				'To the East is another dark room.\n',
				'Back south is the large open area you came from.\n',
				'What will you do?\n',
			],
			exits={'west': 'stair_key_room', 'south': 'north_hall', 'east': 'dark_room'},
			encounter=Encounter(GOBLIN, 2),
		),
		'dark_room': Room(
			id='dark_room',
			description=[
				'The dark room is a dead end...\n',
				'You can only go back West.\n'
				'What will you do?\n',
			],
			exits={'west': 'dark_fork'},
		),
		'stair_key_room': Room(
			id='stair_key_room',
			description=['You pick up the key and turn back towards the corridor you came from.\n'],
			exits={'east': 'dark_fork'},
			encounter=Encounter(SORCERER, 1),
			unlock={'value': 'STAIR_KEY', 'display': False},
			gate=Gate('STAIR_KEY', stair_key_room_open),
		),

		# --- North / east wing ---
		'north_turn': Room(
			id='north_turn',
			description=[
				'South leads back to the entrance.\n',
				'West leads to a staircase!.\n',
				'What will you do?\n',
			],
			exits={'south': 'entrance', 'east': 'east_stairs'},
		),
		'east_stairs': Room(
			id='east_stairs',
			description=[
				'To the north you see stairs to go up, but an iron gate blocks your way.\n',
				'You see a slot for a key, but you don\'t have the right one.\n',
				'Is this the only way up?\n',
				'Back West leads towards the entrance.\n',
				'East leads to a corner of this open area.\n',
				'What will you do?\n',
			],
			exits={'west': 'north_turn', 'east': 'east_corner'},
			gate=Gate('SECOND_STAIR_KEY', east_stairs_open),
		),
		'east_upstairs': Room(
			id='east_upstairs',
			description=GOING_UP,
			transition='UPSTAIRS_EAST',
		),
		'east_corner': Room(
			id='east_corner',
			description=[
				'Back West leads to a staircase.\n',
				'North leads to a corner of the large area you are in.\n',
				'What will you do?\n',
			],
			exits={'west': 'east_stairs', 'north': 'east_bend'},
			encounter=Encounter(GOBLIN, 1),
		),
		'east_bend': Room(
			id='east_bend',
			description=[
				'The South eventually gives access to some stairs.\n',
				'To the East is a dark corridor perfect for ambushes...\n'
				'What will you do?\n',
			],
			exits={'south': 'east_corner', 'east': 'ambush_corridor'},
		),
		'ambush_corridor': Room(
			id='ambush_corridor',
			description=[
				'The corridor continues North. Still perfect for an ambush...\n',
				'To the West is the clearing you first came through.\n',
				'What will you do?\n',
			],
			exits={'west': 'east_bend', 'north': 'corridor_corner'},
			encounter=Encounter(GOBLIN, 1),
		),
		'corridor_corner': Room(
			id='corridor_corner',
			description=[
				'To the West you see a faint glow in the distance\n',
				'But you hear some nasty noises in front of it.\n',
				'Back South is the dark room you were attacked in...'
				'What will you do?\n',
			],
			exits={'west': 'glow_approach', 'south': 'ambush_corridor'},
			encounter=Encounter(GOBLIN, 1),
		),
		'glow_approach': Room(
			id='glow_approach',
			description=[
				'To the West you see a room with a glowing light.\n',
				'Back East, you hear another critter waiting for you...\n',
				'What will you do?\n',
			],
			exits={'west': 'master_weapon_room', 'east': 'corridor_corner'},
			encounter=Encounter(GOBLIN, 1),
		),
		'master_weapon_room': Room(
			id='master_weapon_room',
			description=[
				'You have the best weapon you can get.\n',
				'Go find your way upstairs.',
			],
			exits={'east': 'glow_approach'},
			encounter=Encounter(WARLOCK, 1),
			unlock={'value': 'MASTER_WEAPON', 'display': False},
			gate=Gate('MASTER_WEAPON', master_weapon_room_open),
		),

		# --- East hallway gauntlet ---
		'east_hall': Room(
			id='east_hall',
			description=[
				'You dust yoursef off.\n',
				'Back West is the Castle entrance.\n',
				'East leads to more enemies, but maybe there\'s something beyond...\n',
				'What will you do?\n',
			],
			exits={'west': 'entrance', 'east': 'giant_wharg_hall'},
			encounter=Encounter(GOBLIN, 1),
		),
		'giant_wharg_hall': Room(
			id='giant_wharg_hall',
			description=[
				'You dust yoursef off.\n',
				'Back West is the Castle entrance, but there\'s something creepy in the way.\n',
				'You can hear something up ahead to the East.\n',
				'What will you do?\n',
			],
			exits={'west': 'east_hall', 'east': 'potion_room'},
			encounter=Encounter(GIANT_WHARG, 1),
		),
		'potion_room': Room(
			id='potion_room',
			description=[
				'You\'ve got your super potions filled up.\n',
				'You can only head back through the Hallway onslaught.\n',
			],
			exits={'west': 'giant_wharg_hall'},
			dispenser='super_potions',
		),
	}
	return Phase(name='castle', entry='entrance', rooms=rooms)


castle_level_one = build_level_one()
