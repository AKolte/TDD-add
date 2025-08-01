class StringCalculator:
    """String Calculator implementation following TDD principles"""
    
    def add(self, numbers):
        """Add numbers from a string input"""
        if not numbers:
            return 0
        
        # Handle custom delimiters
        if numbers.startswith('//'):
            delimiter_end = numbers.find('\n')
            delimiter = numbers[2:delimiter_end]
            numbers = numbers[delimiter_end + 1:]
            # Replace newlines with custom delimiter
            numbers = numbers.replace('\n', delimiter)
            return sum(int(num) for num in numbers.split(delimiter))
        
        # Replace newlines with commas to handle both delimiters
        numbers = numbers.replace('\n', ',')
        if ',' in numbers:
            return sum(int(num) for num in numbers.split(','))
        return int(numbers) 