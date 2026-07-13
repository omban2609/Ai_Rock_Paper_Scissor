from ai_core import RPSAI
import time
import random
from collections import Counter
class RPSGame:
    def __init__(self):
        self.ai = RPSAI()
        self.moves = ['rock', 'paper', 'scissors']
        self.move_emojis = {
            'rock': '🪨',
            'paper': '📄',
            'scissors': '✂️'
        }
        self.move_names = {
            'rock': 'Rock 🪨',
            'paper': 'Paper 📄',
            'scissors': 'Scissors ✂️'
        }

    def display_menu(self):
        print("\n" + "="*50)
        print("     🎮 ROCK PAPER SCISSORS - AI EDITION")
        print("="*50)
        stats = self.ai.get_stats()  # ← Get fresh stats
        print(f"📊 Games played: {stats['games']}")
        print(f"🤖 AI Win Rate: {stats['win_rate']}")
        print(f"🧠 Patterns learned: {stats['patterns_learned']}")
        print(f"📈 AI Wins: {stats['wins']} | Your Wins: {stats['losses']} | Ties: {stats['ties']}")  # ← Add this line
        print("="*50)
        print("1. Rock 🪨")
        print("2. Paper 📄")
        print("3. Scissors ✂️")
        print("4. 📊 View Stats")
        print("5. 🗑️ Reset AI Memory")
        print("6. 🏆 Play Against AI (10 rounds)")
        print("7. ❌ Quit")
        print("="*50)
    
    def get_player_move(self):
        while True:
            try:
                choice = input("\n👉 Choose (1-7): ")
                if choice == '1':
                    return 'rock'
                elif choice == '2':
                    return 'paper'
                elif choice == '3':
                    return 'scissors'
                elif choice in ['4', '5', '6', '7']:
                    return choice
                else:
                    print("❌ Invalid choice! Enter 1-7")
            except:
                print("❌ Invalid input!")

    def display_round_result(self, player_move, ai_move, result):
        print(f"\n🧑 You: {self.move_names[player_move]}")
        print(f"🤖 AI:  {self.move_names[ai_move]}")
        print(f"\n{self.get_result_message(result)}")
        
    def get_result_message(self, result):
        if result == 'win':
            return f"🎉 You win! {random.choice(['Nice!','Great job!','Awesome!'])}"
        elif result == 'lose':
            return f"😅 AI wins! {random.choice(['Better luck next time!','I\'m learning!','Unlucky!'])}"
        else:
            return f"🤝 Tie! {random.choice(['Same move!','Great minds think alike!','Equal!'])}"
    
    def show_stats(self):
        stats = self.ai.get_stats()
        print("\n" + "="*40)
        print("📊 AI STATISTICS")
        print("="*40)
        print(f"Total Games: {stats['games']}")
        print(f"AI Wins: {stats['wins']}")
        print(f"Player Wins: {stats['losses']}")
        print(f"Ties: {stats['ties']}")
        print(f"AI Win Rate: {stats['win_rate']}")
        print(f"Patterns Learned: {stats['patterns_learned']}")
        
        # Show what patterns AI knows (optional)
        if stats['patterns_learned'] > 0 and len(self.ai.pattern_memory) > 0:
            print("\n📚 Top 3 Learned Patterns:")
            patterns = sorted(self.ai.pattern_memory.items(), 
                            key=lambda x: len(x[1]), reverse=True)[:3]
            for i, (pattern, follow_ups) in enumerate(patterns, 1):
                pattern_str = ' → '.join(pattern)
                top_follow = Counter(follow_ups).most_common(2)
                follow_str = ', '.join([f"{move}: {count}" for move, count in top_follow])
                print(f"{i}. {pattern_str} → {follow_str}")
        print("="*40)
    
    def play_round(self):
        """Play a single round"""
        player_move = self.get_player_move()
        if player_move in ['4', '5', '6', '7']:
            return player_move
        
        # AI makes move
        ai_move = self.ai.make_move()
        
        # Determine result
        result = self.ai.get_result(player_move, ai_move)
        
        # Learn from this round
        self.ai.learn_pattern(player_move)
        
        # Show results
        self.display_round_result(player_move, ai_move, result)
        self.ai.save_memory()
        
        return 'continue'
    
    def play_tournament(self, rounds=10):
        """Play a tournament of N rounds"""
        print(f"\n🏆 Starting tournament! Best of {rounds} rounds!")
        time.sleep(1)
        
        scores = {'player': 0, 'ai': 0, 'ties': 0}
        
        for round_num in range(1, rounds + 1):
            print(f"\n📋 Round {round_num}/{rounds}")
            
            # Get player move
            while True:
                move = input("Choose (rock/paper/scissors): ").lower()
                if move in ['rock', 'paper', 'scissors']:
                    break
                print("Invalid! Choose rock, paper, or scissors")
            
            # AI move
            ai_move = self.ai.make_move()
            
            # Result
            result = self.ai.get_result(move, ai_move)
            self.ai.learn_pattern(move)

            # Score
            if result == 'win':
                scores['player'] += 1
                print(f"✅ You win! {self.move_emojis[move]} beats {self.move_emojis[ai_move]}")
            elif result == 'lose':
                scores['ai'] += 1
                print(f"❌ AI wins! {self.move_emojis[ai_move]} beats {self.move_emojis[move]}")
            else:
                scores['ties'] += 1
                print(f"🤝 Tie! Both chose {self.move_names[move]}")
            
            # Show current score
            print(f"📊 Score: You {scores['player']} - {scores['ai']} AI (Ties: {scores['ties']})")
            time.sleep(0.5)
            
            # Save after each round
            self.ai.save_memory()

            # Final results
            print("\n" + "="*50)
            print("🏆 TOURNAMENT FINAL RESULTS")
            print("="*50)
            print(f"🧑 You: {scores['player']} wins")
            print(f"🤖 AI: {scores['ai']} wins")
            print(f"🤝 Ties: {scores['ties']}")
            
            if scores['player'] > scores['ai']:
                print("\n🎉 YOU WIN THE TOURNAMENT! Congrats!")
            elif scores['ai'] > scores['player']:
                print("\n🤖 AI WINS THE TOURNAMENT! I'm learning!")
            else:
                print("\n🤝 TIE! We're evenly matched!")
            print("="*50)
            
            return 'continue'
    def run(self):
        """Main game loop"""
        import random
        
        print("\n🤖 Welcome to the AI that LEARNS your patterns!")
        print("The more you play, the better it gets!")
        
        while True:
            self.display_menu()
            action = self.get_player_move()
            
            if action == 'rock' or action == 'paper' or action == 'scissors':
                # Handle as a normal move
                ai_move = self.ai.make_move()
                result = self.ai.get_result(action, ai_move)
                self.ai.learn_pattern(action)
                self.display_round_result(action, ai_move, result)
                self.ai.save_memory()
            elif action == '4':
                self.show_stats()
                
            elif action == '5':
                confirm = input("⚠️ Reset all AI memory? (y/n): ")
                if confirm.lower() == 'y':
                    self.ai.reset()
                    
            elif action == '6':
                self.play_tournament(10)
                
            elif action == '7':
                print("\n👋 Thanks for playing!")
                print(f"Final stats: {self.ai.get_stats()['win_rate']} win rate")
                print(f"Patterns learned: {self.ai.get_stats()['patterns_learned']}")
                self.ai.save_memory()
                break
            # Pause before next round
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    game = RPSGame()
    game.run()