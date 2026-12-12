import time
from phases.castle.first.level_one import castle_loop
from phases.final.final_battle import final_battle
from phases.start import  setPlayerName, introScroll, initialiationLoop
from navigation.engine import explore
from phases.swamp.swamp_graph import swamp_phase
from phases.moat.moat_graph import moat_phase

def main():
	name = setPlayerName()
	player = initialiationLoop(name)
	introScroll(player.name, player)
	# swamp
	swamp_unlocked_values = []

	# moat
	moat_unlocked_values = []

	#castle

	is_running = True

	# Backtracking: re-enter the earlier phase next to where the player left it.
	def back_to_swamp():
		return explore(player, swamp_phase, swamp_unlocked_values, start='keyslot')

	def back_to_bridge():
		return explore(player, moat_phase, moat_unlocked_values, start='castle_approach', on_back=back_to_swamp)

	swamp_result = explore(player, swamp_phase, swamp_unlocked_values)
	if swamp_result is False:
		print('You have died in the swamp. Game over.')
		time.sleep(2)
		return

	# Moat loop and check
	moat_result = explore(player, moat_phase, moat_unlocked_values, on_back=back_to_swamp)
	if moat_result is False:
		print('You have died in the moat. Game over.')
		time.sleep(2)
		return
	
	castle_result = castle_loop(player, is_running, back_to_bridge)
	if castle_result == False:
		print('You have died in the castle. Game over.')
		time.sleep(2)
		return
	
	dragon_battle = final_battle(player)
	if dragon_battle == True:
		print('YOU WIN!!!')
		
	else:
		print('You were so close...')
	time.sleep(2)
	
	# Castle loop and check
