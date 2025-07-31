class StringCalculator:
    """String Calculator implementation following TDD principles"""
    
    def add(self, numbers):
        """Add numbers from a string input"""
        if not numbers:
            return 0
        # Replace newlines with commas to handle both delimiters
        numbers = numbers.replace('\n', ',')
        if ',' in numbers:
            return sum(int(num) for num in numbers.split(','))
        return int(numbers) 