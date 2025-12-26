from env.turn_battle_env import TurnBattleEnv
from evaluation.metrics import evaluate
from agents.rule_based_agent import RuleBasedAgent
from analysis.plot_balance import plot_heatmap
from evaluation.ppo_agent import PPOAgent


#enemy_hps = [80, 100, 120]
#enemy_damages = [8, 10, 12]

enemy_hps = [80, 120, 160, 200]
enemy_damages = [8, 12, 16, 20]

results = []

for hp in enemy_hps:
    for dmg in enemy_damages:
        env = TurnBattleEnv(enemy_hp=hp, enemy_damage=dmg)
        #agent = RuleBasedAgent()
        agent = PPOAgent("ppo_turn_battle")

        stats = evaluate(agent, env)

        results.append({
            "enemy_hp": hp,
            "enemy_damage": dmg,
            **stats
        })

print(results)

plot_heatmap(results)
