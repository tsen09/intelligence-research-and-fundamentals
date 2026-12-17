"""
Implementing a deep reinforcement learning (RL) agent from scratch using a policy gradient method.
Code Inspiration
# https://github.com/8bitmp3/NumPy-org-Tutorial-Policy-Gradients-Deep-RL-with-Pong-from-Scratch/tree/

Run this code from project root:
uv run python machine_learning/reinforcement_learning/policy_gradient/atari_pong_agent/code/deep_rl.py
"""

# Run uv add "gymnasium[atari]"

# imports
import numpy as np
import gymnasium as gym
import ale_py
import matplotlib.pyplot as plt

# instantiate a gym environment for the atari game
gym.register_envs(ale_py)
env = gym.make("ALE/Pong-v5", render_mode="rgb_array")

# review available actions and environment
print(f"Action Space: {env.action_space}")
print(f"Observation Space: {env.observation_space}")
print(f"Action Meanings: {env.unwrapped.get_action_meanings()}")

# save videos of agent's learnings in mp4
env = gym.wrappers.RecordVideo(
    env,
    video_folder="./machine_learning/reinforcement_learning/policy_gradient/atari_pong_agent/video",
    episode_trigger=lambda episode_id: True,
)

# pong screen frames are 210x160 pixels over 3 color dimensions (red, green and blue)
# create a random frame
observation, info = env.reset(seed=42)
random_frame = env.render()
print(random_frame.shape)
plt.imsave(
    "./machine_learning/reinforcement_learning/policy_gradient/atari_pong_agent/frames/pong-random-frame.png",
    random_frame,
)



# finally, close environment
env.close()

