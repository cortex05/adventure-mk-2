"""Moat (bridge) phase as a room graph.

Transliterated from phases/moat/moat_coordinates.py: every reachable grid cell
becomes a Room, "HOLDER" filler cells are dropped, and [row][col] links become
named exits. Enemy ids and battle_chance values are preserved unchanged.
The grid's 'BACK_TO_SWAMP' cell becomes a room with transition='BACK'; where
each transition leads is defined in phases/world.py."""

from navigation.models import Encounter, Gate, Phase, Room

WHARG_OR_GOBLIN = [1, 2]
GOBLIN = [2]
DUKE = [3]


def build_moat() -> Phase:
	# Gate variant (was the grid's alt_pathway block).
	armor_house_open = Room(
		id='armor_house_open',
		description=['You already plundered the leg armor. You can only head back to the bridge.\n'],
		exits={'south': 'island'},
		on_first_enter=[''],
		first_token='LEVEL_TWO_LEG_ARMOR',
	)

	rooms = {
		'bridge': Room(
			id='bridge',
			description=[
				'You\'re on the bridge to cross the moat.\n',
				'The only way is through... Or you can go back to the swamp.\n',
				'What will you do?\n',
			],
			exits={'north': 'crossroads', 'south': 'swamp_return'},
		),
		'swamp_return': Room(
			id='swamp_return',
			description=['You head back to the swamp\n'],
			transition='BACK',
		),
		'crossroads': Room(
			id='crossroads',
			description=[
				'To the West, in the distance, is a shed on a broken structure.\n',
				'To the North is a long path to the Castle.\n',
				'The South leads back to the Northern Swamp Entrance.\n',
				'What will you do?\n',
			],
			exits={'west': 'broken_structure', 'north': 'mid_bridge', 'south': 'bridge'},
			encounter=Encounter(WHARG_OR_GOBLIN, 2),
		),
		'broken_structure': Room(
			id='broken_structure',
			description=[
				'The shed is one trek to the West away.\n',
				'East is back to the bridge.',
			],
			exits={'west': 'shed', 'east': 'crossroads'},
			encounter=Encounter(GOBLIN, 2),
		),
		'shed': Room(
			id='shed',
			description=[
				'Aaaaand it\'s a dead end.\n',
				'You can only go East over the broken structure to the bridge.\n',
				'What will you do?\n',
			],
			exits={'east': 'broken_structure'},
			dispenser='potions_two',
		),
		'mid_bridge': Room(
			id='mid_bridge',
			description=[
				'The castle is just a little further north.\n',
				'To the east is a perfectly placed series of small islands.\n',
				'South heads backtracks to the swamp.\n',
			],
			exits={'north': 'castle_approach', 'south': 'crossroads', 'east': 'island'},
		),
		'island': Room(
			id='island',
			description=[
				'You step onto a small island, to the north is another Island with a small building.\n',
				'Back West is the bridge to the swamp.\n',
			],
			exits={'west': 'mid_bridge', 'north': 'armor_house'},
		),
		'armor_house': Room(
			id='armor_house',
			description=['Now that you got the new leg armor, you might as well head back to the bridge.\n'],
			exits={'south': 'island'},
			encounter=Encounter(DUKE, 1),
			unlock={'value': 'LEVEL_TWO_LEG_ARMOR', 'display': False},
			gate=Gate('LEVEL_TWO_LEG_ARMOR', armor_house_open),
		),
		'castle_approach': Room(
			id='castle_approach',
			description=[
				'To the North is the castle entrance.\n',
				'To the South is the path to the swamp.\n',
				'What will you do?\n',
			],
			exits={'north': 'castle_door', 'south': 'mid_bridge'},
			encounter=Encounter(WHARG_OR_GOBLIN, 2),
		),
		'castle_door': Room(
			id='castle_door',
			description=['You are past the moat! You open the door and step into the castle...\n'],
			transition='VICTORY',
		),
	}
	return Phase(name='moat', entry='bridge', rooms=rooms)


moat_phase = build_moat()
