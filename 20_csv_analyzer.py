# Data Analysis with CSV
import csv
from statistics import mean, median, stdev

class CSVAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.data = []
        self.load_data()
    
    def load_data(self):
        """Load CSV data"""
        try:
            with open(self.filename, 'r') as f:
                reader = csv.DictReader(f)
                self.data = list(reader)
        except FileNotFoundError:
            print(f"File '{self.filename}' not found!")
    
    def get_numeric_column(self, column):
        """Extract numeric values from column"""
        try:
            return [float(row[column]) for row in self.data if row[column]]
        except (ValueError, KeyError):
            return []
    
    def analyze_column(self, column):
        """Analyze a numeric column"""
        values = self.get_numeric_column(column)
        if not values:
            return None
        
        return {
            'mean': round(mean(values), 2),
            'median': round(median(values), 2),
            'min': min(values),
            'max': max(values),
            'stdev': round(stdev(values), 2) if len(values) > 1 else 0
        }
    
    def row_count(self):
        """Get number of rows"""
        return len(self.data)

if __name__ == "__main__":
    analyzer = CSVAnalyzer("data.csv")
    print(f"Total rows: {analyzer.row_count()}")
