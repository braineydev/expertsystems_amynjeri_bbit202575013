"""
Learning_Agent_Simulation.py
A simple reinforcement learning agent using Q-learning to navigate a 3x3 grid.
"""

import random

import numpy as np

# Grid environment: 3x3
states = [(i, j) for i in range(3) for j in range(3)]
actions = ["up", "down", "left", "right"]

# Goal position
goal = (2, 2)

# Initialize Q-table
Q = {(state, action): 0 for state in states for action in actions}

# Parameters
alpha = 0.1  # learning rate
gamma = 0.9  # discount factor
epsilon = 0.2  # exploration rate
episodes = 50


# Function to get next state based on action
def next_state(state, action):
    i, j = state
    if action == "up" and i > 0:
        i -= 1
    elif action == "down" and i < 2:
        i += 1
    elif action == "left" and j > 0:
        j -= 1
    elif action == "right" and j < 2:
        j += 1
    return (i, j)


# Function to get reward
def get_reward(state):
    return 1 if state == goal else -0.1


# Training loop
for episode in range(episodes):
    state = random.choice(states)
    total_reward = 0
    steps = 0
    while state != goal and steps < 20:
        # Choose action (epsilon-greedy)
        if random.uniform(0, 1) < epsilon:
            action = random.choice(actions)
        else:
            q_values = [Q[(state, a)] for a in actions]
            action = actions[np.argmax(q_values)]

        # Take action
        new_state = next_state(state, action)
        reward = get_reward(new_state)
        total_reward += reward

        # Update Q-value
        old_q = Q[(state, action)]
        next_max_q = max([Q[(new_state, a)] for a in actions])
        Q[(state, action)] = old_q + alpha * (reward + gamma * next_max_q - old_q)

        # Move to new state
        state = new_state
        steps += 1

    print(f"Episode {episode+1}: Total Reward = {total_reward:.2f}, Steps = {steps}")

# Show learned Q-values for states near goal
print("\nLearned Q-values for states near goal:")
for s in [(1, 2), (2, 1), (2, 2)]:
    print(s, {a: round(Q[(s, a)], 2) for a in actions})
    print(s, {a: round(Q[(s, a)], 2) for a in actions})
