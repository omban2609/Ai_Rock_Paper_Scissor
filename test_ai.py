from ai_core import RPSAI
import random
from collections import Counter
def test_ai_learning():
    print("🧪 Testing AI Learning...")
    ai = RPSAI()
    
    # Simulate player with a pattern
    player_pattern = ['rock', 'rock', 'paper', 'rock', 'rock', 'paper']
    total_tests = 50
    
    print(f"Testing with pattern: {player_pattern}")
    print("This pattern repeats every 6 moves")
    print("-" * 40)
    
    correct_predictions = 0
    total_predictions = 0
    
    for i in range(total_tests):
        # Simulate player moves
        player_move = player_pattern[i % len(player_pattern)]
        
        # AI predicts (if it has history)
        if len(ai.history) >= ai.pattern_length:
            predicted = ai.predict_next_move()
            total_predictions += 1
            
            # Check if AI would have won
            ai_move = ai.get_winning_move(predicted)
            if ai_move == ai.loses_to[player_move]:
                correct_predictions += 1
        
        # AI learns from this move
        ai.learn_pattern(player_move)
        
        # Show progress every 10 games
        if (i + 1) % 10 == 0:
            print(f"After {i+1} games: Learned {len(ai.pattern_memory)} patterns")
    
    # Calculate accuracy
    if total_predictions > 0:
        accuracy = (correct_predictions / total_predictions) * 100
    else:
        accuracy = 0
    
    print("-" * 40)
    print(f"📊 Results:")
    print(f"  ✅ Correct predictions: {correct_predictions}/{total_predictions}")
    print(f"  🎯 Prediction Accuracy: {accuracy:.1f}%")
    print(f"  📚 Patterns learned: {len(ai.pattern_memory)}")
    print(f"  💾 Memory saved to ai_memory.json")
    
    # Show what the AI learned
    if len(ai.pattern_memory) > 0:
        print("\n📖 What the AI learned:")
        for pattern, follow_ups in list(ai.pattern_memory.items())[:3]:
            pattern_str = ' → '.join(pattern)
            most_common = Counter(follow_ups).most_common(1)[0]
            print(f"  Pattern: {pattern_str} → Most common next: {most_common[0]} ({most_common[1]} times)")
    
    return accuracy

if __name__ == "__main__":
    test_ai_learning()