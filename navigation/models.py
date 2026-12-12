from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable


@dataclass
class Encounter:
	"""A possible fight in a room. Kept identical to the grid semantics for the
	prototype: a battle triggers only when randint(1, battle_chance) == battle_chance."""
	enemies: list
	battle_chance: int


@dataclass
class Gate:
	"""Swaps a room for an alternate variant once `needs` has been unlocked
	(via player key items or the phase's unlocked-token list). Replaces the old
	block_value + alt_pathway pair."""
	needs: str
	opens_to: Room


@dataclass
class Room:
	id: str
	description: list = field(default_factory=list)
	exits: dict = field(default_factory=dict)          # "north" -> room id
	encounter: Encounter | None = None
	gate: Gate | None = None
	dispenser: str | None = None                        # item_type for handle_dispenser
	unlock: dict | None = None                          # {'value': ..., 'display': ...} for handle_unlock
	transition: str | None = None                       # leaves the phase; looked up in World.links
	on_first_enter: list | None = None                  # one-time text (was alt_description)
	first_token: str | None = None                      # token appended once on_first_enter shows
	on_enter: Callable | None = None                    # hook(player) run once per visit, before the description


@dataclass
class Phase:
	name: str                                           # used in the death message
	entry: str
	rooms: dict                                         # room id -> Room


@dataclass
class World:
	"""The graph of phases. Stepping into a room with a `transition` ends that
	phase's explore(); links[(phase_id, transition)] gives the (phase_id, room_id)
	to continue in, or None when the world is complete."""
	entry: str                                          # phase id to start in
	phases: dict                                        # phase id -> Phase
	links: dict                                         # (phase id, transition) -> (phase id, room id) | None
