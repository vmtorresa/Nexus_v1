from stable_baselines3 import PPO

from traffic_env import TrafficEnv


env=TrafficEnv()


model=PPO(
"MlpPolicy",
env
)


model.learn(
50000
)


model.save(
"semaforoIA"
)