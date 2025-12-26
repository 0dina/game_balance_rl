from detection.state_detector import StateDetector


def evaluate(agent, env, episodes=1000):
    detector = StateDetector()

    wins = 0
    steps = []

    for _ in range(episodes):
        obs, _ = env.reset()
        done = False
        step = 0
        reward = 0.0

        while not done:
            # --- detection layer ---
            belief = detector.detect(obs)

            # --- decision ---
            action = agent.act(belief)

            # --- environment step ---
            obs, reward, done, _, _ = env.step(action)
            step += 1

        if reward > 0:
            wins += 1
        steps.append(step)

    return {
        "win_rate": wins / episodes,
        "avg_steps": sum(steps) / len(steps)
    }
