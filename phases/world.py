"""How the phases connect: the graph of graphs.

Each link maps (phase id, transition) -> (phase id, room id to start in).
A link to None means the world is complete (on to the final battle).
Re-entry rooms match where the old grid loops left the player when backtracking."""

from navigation.models import World
from phases.castle.first.level_one_graph import castle_level_one
from phases.castle.second.level_two_graph import castle_level_two
from phases.moat.moat_graph import moat_phase
from phases.swamp.swamp_graph import swamp_phase

world = World(
	entry='swamp',
	phases={
		'swamp': swamp_phase,
		'moat': moat_phase,
		'castle_one': castle_level_one,
		'castle_two': castle_level_two,
	},
	links={
		('swamp', 'VICTORY'): ('moat', 'bridge'),

		('moat', 'BACK'): ('swamp', 'keyslot'),
		('moat', 'VICTORY'): ('castle_one', 'entrance'),

		('castle_one', 'BACK'): ('moat', 'castle_approach'),
		('castle_one', 'UPSTAIRS_WEST'): ('castle_two', 'west_landing'),
		('castle_one', 'UPSTAIRS_EAST'): ('castle_two', 'east_landing'),

		('castle_two', 'DOWNSTAIRS_WEST'): ('castle_one', 'west_stairs'),
		('castle_two', 'DOWNSTAIRS_EAST'): ('castle_one', 'east_stairs'),
		('castle_two', 'DRAGON'): None,
	},
)
