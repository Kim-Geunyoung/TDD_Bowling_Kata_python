#.package bowlig

# import org.junit.jupiter.api.Test

from main.python.bowling.game import Game

# gutter game : 0
# pytest를 하기 위해서는 class 이름 맨 앞에 TEST로 시작
class TestBowlingGame:
    def setup_method(self):
        self.game = Game()
        
    def roll_many(self, n, pins):
        for _ in range(n):
            self.game.roll(pins)
        
        
    def test_gutter_game(self):
        # 20번 공을 굴려서 모두 0점 (gutter)
        self.roll_many(20, 0)
        
        assert self.game.score() == 0
        
        
    def test_all_ones(self):
        # 20번 공을 굴려서 모두 1점
        self.roll_many(20, 1)
        
        assert self.game.score() == 20
    
    
    def test_one_spare(self):
        self.roll_spare()
        self.game.roll(pins=3)
        self.roll_many(17, 0)
        
        assert self.game.score() == (10+3+3)
    
    def roll_spare(self):
        self.game.roll(pins=5)
        self.game.roll(pins=5)
        
        
    def test_one_strike(self):
        self.roll_strike()
        self.game.roll(pins=3)
        self.game.roll(pins=4)
        self.roll_many(16, 0)
        
        assert self.game.score() == 24
        
    def roll_strike(self):
        self.game.roll(pins=10)
        
    
    def test_perfect_game(self):
        self.roll_many(12, 10)
        
        assert self.game.score() == 300