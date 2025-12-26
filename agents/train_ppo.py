# agents/train_ppo.py
from stable_baselines3 import PPO
from env.turn_battle_env import TurnBattleEnv

def main():
    env = TurnBattleEnv(enemy_hp=100, enemy_damage=10)

    model = PPO(
        "MlpPolicy",
        env,
        verbose=1,
        learning_rate=3e-4,
        n_steps=1024,
        batch_size=64,
        gamma=0.99
    )

    model.learn(total_timesteps=100_000)
    model.save("ppo_turn_battle")

if __name__ == "__main__":
    main()
