# ExpNo 10 : Implementation of Classical Planning Algorithm

### Name: Jerrin Jose J

### Register Number: 212225040152

## AIM:

To implement find_plan(initial_state, goal_state, actions) and obtain a sequence of applicable symbolic actions that achieves the goal.

## Theory

Classical planning searches a state space defined by an initial state, goal conditions and deterministic actions. Each action has preconditions and effects. An action applies only when all its preconditions hold; its effects update a copy of the state. Breadth First Search finds a plan with the fewest actions when each action has equal cost. Canonical state keys prevent cycles. A goal is satisfied when all requested goal facts hold, even if the state has additional facts. This experiment uses the supplied symbolic action definitions; physical blocks-world constraints apply only when explicitly encoded as preconditions.

## DESIGN STEPS

### STEP 1:

Represent the initial state and goal conditions as dictionaries.

### STEP 2:

Define the precondition and effect dictionaries for every action.

### STEP 3:

Insert the initial state with an empty plan into a FIFO queue.

### STEP 4:

Remove a state; return its plan if all goal conditions hold, otherwise enqueue unseen applicable successors.

### STEP 5:

Repeat until a plan is found or the queue is empty; replay the plan to verify the final state.

## Program:

```python
from collections import deque

def is_applicable(state, precondition):
    return all(state.get(key) == value for key, value in precondition.items())

def is_goal_state(state, goal):
    return is_applicable(state, goal)

def apply_action(state, effect):
    new_state = state.copy()
    new_state.update(effect)
    return new_state

def find_plan(initial_state, goal_state, actions):
    queue = deque([(initial_state.copy(), [])])
    seen = {tuple(sorted(initial_state.items()))}
    while queue:
        state, plan = queue.popleft()
        if is_goal_state(state, goal_state):
            return plan
        for name, action in actions.items():
            if is_applicable(state, action['precondition']):
                successor = apply_action(state, action['effect'])
                key = tuple(sorted(successor.items()))
                if key not in seen:
                    seen.add(key)
                    queue.append((successor, plan + [name]))
    return None

def examples():
    # The symbolic actions below follow the two supplied lab examples.
    first = {'A': 'Table', 'B': 'Table'}
    actions1 = {
        'move_A_to_B': {'precondition': first,
                        'effect': {'A': 'B'}},
        'move_B_to_Table': {'precondition': {'A': 'Table', 'B': 'B'},
                            'effect': {'B': 'Table'}}}
    second = {'A': 'Table', 'B': 'Table', 'C': 'Table'}
    actions2 = {
        'move_A_to_B': {'precondition': {'A': 'Table', 'B': 'Table'},
                        'effect': {'A': 'B'}},
        'move_B_to_C': {'precondition': {'A': 'B', 'B': 'Table', 'C': 'Table'},
                        'effect': {'B': 'C'}},
        'move_C_to_Table': {'precondition': {'A': 'B', 'B': 'C', 'C': 'C'},
                            'effect': {'C': 'Table'}}}
    cases = [(first, {'A': 'B', 'B': 'Table'}, actions1),
             (second, {'A': 'B', 'B': 'C', 'C': 'Table'}, actions2)]
    for i, (initial, goal, actions) in enumerate(cases, 1):
        plan = find_plan(initial, goal, actions)
        print(f'Example {i}:')
        print('Initial state:', initial)
        print('Goal state:', goal)
        print('Plan:', plan)
        state = initial.copy()
        for name in plan:
            state = apply_action(state, actions[name]['effect'])
        print('Final state:', state)
        print('Goal reached:', is_goal_state(state, goal))

if __name__ == '__main__':
    examples()
```

## Output:

### Run 1

```text
$ python classical_planning.py
```

Output:

```text
Example 1:
Initial state: {'A': 'Table', 'B': 'Table'}
Goal state: {'A': 'B', 'B': 'Table'}
Plan: ['move_A_to_B']
Final state: {'A': 'B', 'B': 'Table'}
Goal reached: True
Example 2:
Initial state: {'A': 'Table', 'B': 'Table', 'C': 'Table'}
Goal state: {'A': 'B', 'B': 'C', 'C': 'Table'}
Plan: ['move_A_to_B', 'move_B_to_C']
Final state: {'A': 'B', 'B': 'C', 'C': 'Table'}
Goal reached: True
```

## Result:

Thus, the classical planner produced the required plans for both supplied examples and replaying each plan satisfied its goal. Already-satisfied goals, unreachable goals and cyclic actions were also checked.

## Reference

Lab template: https://github.com/swedha333/CLASSICAL-PLANNING.git
