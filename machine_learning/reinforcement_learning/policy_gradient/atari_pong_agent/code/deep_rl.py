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

# preprocess frames for training
# helper function
def frame_preprocessing(observation_frame):
    # Crop the frame.
    observation_frame = observation_frame[35:195]
    # Downsample the frame by a factor of 2.
    observation_frame = observation_frame[::2,::2,0]
    # Remove the background and apply other enhancements.
    observation_frame[observation_frame == 144] = 0 # Erase the background (type 1).
    observation_frame[observation_frame == 109] = 0 # Erase the background (type 2).
    observation_frame[observation_frame != 0] = 1 # Set the items (rackets, ball) to 1.
    # Return the preprocessed frame as a 1D floating-point array.
    return observation_frame.astype(np.float)

# preprocess random frame created above
preprocessed_random_frame = frame_preprocessing(random_frame)
print(preprocessed_random_frame.shape)
plt.imsave(
    "./machine_learning/reinforcement_learning/policy_gradient/atari_pong_agent/frames/pong-preprocessed-random-frame.png",
    preprocessed_random_frame,
    cmap='gray'
)

# hyperparameters
H = 200 # number of hidden layer neurons
batch_size = 10 # every how many episodes to do a param update?
learning_rate = 1e-4
gamma = 0.99 # discount factor for reward
decay_rate = 0.99 # decay factor for RMSProp leaky sum of grad^2
resume = False # resume from previous checkpoint?
render = False

# model initialization
D = 80 * 80 # input dimensionality: 80x80 grid

# finally, close environment
env.close()