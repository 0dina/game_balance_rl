class RuleBasedAgent:
    def act(self, obs):
        player_hp, enemy_hp, _ = obs
        if player_hp < 30:
            return 2  # heal
        return 0      # attack
