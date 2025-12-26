import random


class StateDetector:
    """
    Simulates imperfect state observation.
    (Detection / perception layer)
    """

    def __init__(self, noise_std=0.0):
        self.noise_std = noise_std

    def detect(self, obs):
        """
        obs: true environment observation (dict or array)
        return: noisy / partial belief state
        """
        if isinstance(obs, dict):
            belief = obs.copy()
            for k in belief:
                if isinstance(belief[k], (int, float)):
                    belief[k] += random.gauss(0, self.noise_std)
            return belief

        # fallback (array-like)
        return obs
