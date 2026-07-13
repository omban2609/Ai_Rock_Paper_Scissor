import random
from collections import defaultdict, Counter
import json
import os

class RPSAI:
    def __init__(self):
        self.moves = ['rock', 'paper', 'scissors']
        self.history = []
        self.pattern_length = 3
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.total_games = 0
        
        # Pattern memory
        self.pattern_memory = defaultdict(list)
        
        # Track which moves beat which
        self.beats = {
            'rock': 'scissors',
            'paper': 'rock', 
            'scissors': 'paper'
        }
        self.loses_to = {
            'rock': 'paper',
            'paper': 'scissors',
            'scissors': 'rock'
        }
        
        # Load memory if exists
        self.load_memory()
    
    def load_memory(self):
        """Load learned patterns from file"""
        try:
            if os.path.exists('ai_memory.json'):
                with open('ai_memory.json', 'r') as f:
                    data = json.load(f)
                    # Convert string keys back to tuples
                    self.pattern_memory = defaultdict(list)
                    for key, value in data['patterns'].items():
                        # Convert string like "['rock','paper']" back to tuple
                        pattern_tuple = tuple(key.strip("[]").replace("'", "").split(", "))
                        self.pattern_memory[pattern_tuple] = value
                    
                    self.wins = data.get('wins', 0)
                    self.losses = data.get('losses', 0)
                    self.ties = data.get('ties', 0)
                    self.total_games = data.get('total_games', 0)
                    print(f"📚 Loaded memory: {self.total_games} games learned!")
        except Exception as e:
            print(f"🆕 No memory found - starting fresh! ({e})")
    
    def save_memory(self):
        """Save learned patterns to file"""
        try:
            # Convert tuple keys to strings for JSON
            patterns_to_save = {}
            for key, value in self.pattern_memory.items():
                # Convert tuple to string representation
                key_str = str(list(key))
                patterns_to_save[key_str] = value
            
            data = {
                'patterns': patterns_to_save,
                'wins': self.wins,
                'losses': self.losses,
                'ties': self.ties,
                'total_games': self.total_games
            }
            
            with open('ai_memory.json', 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Could not save memory: {e}")
    
    def learn_pattern(self, player_move):
        """Learn patterns from player's move history"""
        if len(self.history) >= self.pattern_length:
            # Create pattern from last N moves
            pattern = tuple(self.history[-self.pattern_length:])
            self.pattern_memory[pattern].append(player_move)
        
        # Add current move to history
        self.history.append(player_move)
        self.total_games += 1
        
        # Keep history manageable
        if len(self.history) > 1000:
            self.history = self.history[-1000:]
        
        # Save after learning
        self.save_memory()
    
    def predict_next_move(self):
        """Predict what the player will do next"""
        if len(self.history) < self.pattern_length:
            return random.choice(self.moves)
        
        pattern = tuple(self.history[-self.pattern_length:])
        
        if pattern in self.pattern_memory and self.pattern_memory[pattern]:
            follow_ups = self.pattern_memory[pattern]
            prediction = Counter(follow_ups).most_common(1)[0][0]
            
            if len(follow_ups) < 2:
                if random.random() < 0.3:
                    prediction = random.choice(self.moves)
            
            return prediction
        
        if len(self.history) > 10:
            most_common = Counter(self.history).most_common(1)[0][0]
            return most_common
        
        return random.choice(self.moves)
    
    def get_winning_move(self, predicted_player_move):
        """Choose a move that beats the predicted player move"""
        return self.loses_to[predicted_player_move]
    
    def make_move(self):
        """Main AI move logic"""
        predicted = self.predict_next_move()
        ai_move = self.get_winning_move(predicted)
        
        if len(self.history) > 5 and random.random() < 0.15:
            ai_move = random.choice(self.moves)
            while ai_move == predicted and len(self.moves) > 1:
                ai_move = random.choice(self.moves)
        
        return ai_move
    
    def get_result(self, player_move, ai_move):
        """Determine the result of a round"""
        if player_move == ai_move:
            self.ties += 1
            return 'tie'
        elif self.beats[player_move] == ai_move:
            self.wins += 1
            return 'win'
        else:
            self.losses += 1
            return 'lose'
    
    def get_stats(self):
        """Get AI's statistics"""
        return {
            'games': self.total_games,
            'wins': self.wins,
            'losses': self.losses,
            'ties': self.ties,
            'win_rate': f"{(self.wins/self.total_games*100 if self.total_games > 0 else 0):.1f}%",
            'patterns_learned': len(self.pattern_memory)
        }

    def reset(self):
        """Reset AI memory"""
        self.history = []
        self.pattern_memory = defaultdict(list)
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.total_games = 0
        if os.path.exists('ai_memory.json'):
            os.remove('ai_memory.json')
        print("🗑️ Memory reset!")