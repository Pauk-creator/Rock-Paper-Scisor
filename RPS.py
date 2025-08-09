# RPS.py
# Rock-Paper-Scissors AI player

# Helper to predict opponent's next move
def predict_opponent(opponent_history, pattern_length=3):
    if len(opponent_history) < pattern_length:
        return None

    pattern = opponent_history[-pattern_length:]
    history_str = "".join(opponent_history)

    # Find all matches of the pattern in history
    possible_next = []
    for i in range(len(history_str) - pattern_length):
        if history_str[i:i+pattern_length] == "".join(pattern):
            possible_next.append(history_str[i+pattern_length])

    if possible_next:
        # Most common next move
        return max(set(possible_next), key=possible_next.count)
    return None

# Main player function
def player(prev_play, opponent_history=[]):
    # Save opponent's last move
    if prev_play:
        opponent_history.append(prev_play)

    # If no history, start with "R"
    if not opponent_history:
        return "R"

    # Try to predict next move
    predicted_move = predict_opponent(opponent_history, pattern_length=3)

    # Default guess if no prediction yet
    if not predicted_move:
        predicted_move = opponent_history[-1]

    # Choose a counter move
    counter_moves = {"R": "P", "P": "S", "S": "R"}
    return counter_moves[predicted_move]
