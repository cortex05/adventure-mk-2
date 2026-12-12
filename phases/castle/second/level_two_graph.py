"""Castle level two as a room graph.

Transliterated from phases/castle/second/level_two_coordinates.py: every reachable
grid cell becomes a Room, "HOLDER" filler cells are dropped, and [row][col] links
become named exits. The grid's single-string descriptions are split into lines.

Transition rooms (where each one leads is defined in phases/world.py):
  west_downstairs -> 'DOWNSTAIRS_WEST'  (was 'TO_WEST_STAIRS_ENTRANCE')
  east_downstairs -> 'DOWNSTAIRS_EAST'  (was 'TO_EAST_STAIRS_ENTRANCE')
  dragon_stairs   -> 'DRAGON'           (was 'TO_DRAGON')"""

from navigation.models import Gate, Phase, Room
from utility.nav_functions import dragon_warning

GOING_DOWN = ['You head downstairs\n']


def build_level_two() -> Phase:
	# Gate variant (was the grid's alt_pathway block).
	chest_armor_room_open = Room(
		id='chest_armor_room_open',
		description=[
			'The Chestplate pedestal is empty now. resting here.\n',
			'You can head West towards a turn in the path.\n',
			'Or head North along the Eastern Hallway.',
		],
		exits={'west': 'east_junction', 'north': 'east_hall_south'},
		on_first_enter=[''],
		first_token='LEVEL_TWO_CHEST_ARMOR',
	)

	rooms = {
		# --- West stairs and the Northern Hallway ---
		'west_landing': Room(
			id='west_landing',
			description=[
				'You made it to the second floor!\n',
				'You can head back South to the first floor.\n',
				'Or you can head East to along the Northern Hallway',
			],
			exits={'south': 'west_downstairs', 'east': 'north_hall_west'},
		),
		'west_downstairs': Room(
			id='west_downstairs',
			description=GOING_DOWN,
			transition='DOWNSTAIRS_WEST',
		),
		'north_hall_west': Room(
			id='north_hall_west',
			description=[
				'West heads to the stairs downward.\n',
				'East continues down a long Hallway.',
			],
			exits={'west': 'west_landing', 'east': 'north_hall_east'},
		),
		'north_hall_east': Room(
			id='north_hall_east',
			description=[
				'West heads to the stairs downward.\n',
				'South leads to a turn in the path.',
			],
			exits={'west': 'north_hall_west', 'south': 'shadowy_bend'},
		),
		'shadowy_bend': Room(
			id='shadowy_bend',
			description=[
				'West heads to a bend in the path with a shadowy outcrop.\n',
				'North leads back to the Northern Hallway..',
			],
			exits={'west': 'potion_outcrop', 'north': 'north_hall_east'},
		),
		'potion_outcrop': Room(
			id='potion_outcrop',
			description=[
				'You\'ve got your super potions filled up.\n',
				'You can head East towards a long trek downstairs.\n',
				'Or head South towards the Southern Hallway.',
			],
			exits={'south': 'south_hall_west', 'east': 'shadowy_bend'},
			dispenser='super_potions',
		),

		# --- Southern Hallway and the dragon ---
		'south_hall_west': Room(
			id='south_hall_west',
			description=[
				'North heads to a bend in the path with a shadowy outcrop.\n',
				'East moves along the Southern Hallway.',
			],
			exits={'north': 'potion_outcrop', 'east': 'south_hall'},
		),
		'south_hall': Room(
			id='south_hall',
			description=[
				'West heads to a turn in the Southern Hallway.\n',
				'East moves towards a reddish light...',
			],
			exits={'west': 'south_hall_west', 'east': 'dragon_door'},
		),
		'dragon_door': Room(
			id='dragon_door',
			description=[
				'West moves along the Southern Hallway.\n',
				'East moves back towards a turn in the path.\n',
				'North is past the point of no return.',
			],
			exits={'west': 'south_hall', 'north': 'dragon_stairs', 'east': 'south_hall_east'},
			on_enter=dragon_warning,
		),
		'dragon_stairs': Room(
			id='dragon_stairs',
			description=['You head up the stairs to the Dragon. Let\'s go!\n'],
			transition='DRAGON',
		),
		'south_hall_east': Room(
			id='south_hall_east',
			description=[
				'West moves towards a reddish light...\n',
				'North heads towards a turn in the path.',
			],
			exits={'west': 'dragon_door', 'north': 'east_junction'},
		),

		# --- East stairs and the Eastern Hallway ---
		'east_junction': Room(
			id='east_junction',
			description=[
				'South leads to the Southern Hallway.\n',
				'East leads to the Eastern Hallway.',
			],
			exits={'south': 'south_hall_east', 'east': 'chest_armor_room'},
		),
		'chest_armor_room': Room(
			id='chest_armor_room',
			description=[
				'You got some serious protection now.\n',
				'You can head West towards a turn in the path.\n',
				'Or head North along the Eastern Hallway.',
			],
			exits={'west': 'east_junction', 'north': 'east_hall_south'},
			unlock={'value': 'LEVEL_TWO_CHEST_ARMOR', 'display': False},
			gate=Gate('LEVEL_TWO_CHEST_ARMOR', chest_armor_room_open),
		),
		'east_hall_south': Room(
			id='east_hall_south',
			description=[
				'North heads to the stairs downward.\n',
				'South leads to a glowing room...',
			],
			exits={'north': 'east_hall_north', 'south': 'chest_armor_room'},
		),
		'east_hall_north': Room(
			id='east_hall_north',
			description=[
				'West heads to the stairs downward.\n',
				'South continues down a long Hallway.',
			],
			exits={'west': 'east_landing', 'south': 'east_hall_south'},
		),
		'east_landing': Room(
			id='east_landing',
			description=[
				'You made it to the second floor!\n',
				'You can head back South to the first floor.\n',
				'Or you can head East to the Eastern Hallway',
			],
			exits={'south': 'east_downstairs', 'east': 'east_hall_north'},
		),
		'east_downstairs': Room(
			id='east_downstairs',
			description=GOING_DOWN,
			transition='DOWNSTAIRS_EAST',
		),
	}
	return Phase(name='castle', entry='west_landing', rooms=rooms)


castle_level_two = build_level_two()
