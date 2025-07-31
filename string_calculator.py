class StringCalculator:
    """String Calculator implementation following TDD principles"""
    
    def add(self, numbers):
        """Add numbers from a string input"""
        if not numbers:
            return 0
        if ',' in numbers:
            return sum(int(num) for num in numbers.split(','))
        return int(numbers) 