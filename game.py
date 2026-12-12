import time
from phases.final.final_battle import final_battle
from phases.start import  setPlayerName, introScroll, initialiationLoop
from navigation.engine import run_world
from phases.world import world

def main():
	name = setPlayerName()
	player = initialiationLoop(name)
	introScroll(player.name, player)

	# Swamp -> moat -> castle (both levels), including all backtracking.
	# Returns False (after printing the death message) if the player dies.
	if run_world(player, world) is False:
		return

	dragon_battle = final_battle(player)
	if dragon_battle == True:
		print('YOU WIN!!!')
	elif dragon_battle is None:
		print('You fled the Dragon\'s Lair. The kingdom will have to wait for another hero...')
	else:
		print('You were so close...')
	time.sleep(2)
