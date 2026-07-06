import numpy as np
import gymnasium as gym


class TrafficEnv(gym.Env):
    metadata = {"render_modes": []}

    def __init__(self):
        super().__init__()
        self.observation_space = gym.spaces.Box(low=0, high=100, shape=(2,), dtype=np.float32)
        self.action_space = gym.spaces.Discrete(2)
        self.norte = 20
        self.sur = 5

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self.norte = 20
        self.sur = 5
        return np.array([self.norte, self.sur], dtype=np.float32), {}

    def step(self, action):
        if action == 0:
            self.norte += 3
            self.sur += 1
        else:
            self.norte += 1
            self.sur += 3

        obs = np.array([self.norte, self.sur], dtype=np.float32)

        if self.norte > self.sur:
            reward = 1.0
        elif self.sur > self.norte:
            reward = -1.0
        else:
            reward = 0.0

        terminated = False
        truncated = False
        info = {
            "decision": "verde_norte" if self.norte > self.sur else "verde_sur" if self.sur > self.norte else "amarillo"
        }

        return obs, reward, terminated, truncated, info

