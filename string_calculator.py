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
            num_list = [int(num) for num in numbers.split(delimiter)]
        else:
            # Replace newlines with commas to handle both delimiters
            numbers = numbers.replace('\n', ',')
            if ',' in numbers:
                num_list = [int(num) for num in numbers.split(',')]
            else:
                num_list = [int(numbers)]
        
        # Check for negative numbers
        negatives = [num for num in num_list if num < 0]
        if negatives:
            negative_str = ','.join(str(num) for num in negatives)
            raise ValueError(f"negative numbers not allowed {negative_str}")
        
        return sum(num_list) 