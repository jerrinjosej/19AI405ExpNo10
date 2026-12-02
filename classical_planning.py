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
