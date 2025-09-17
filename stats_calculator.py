# Descriptive Statistics Calculator  
# This project calculates mean, median, mode, variance, and standard deviation of a dataset using pure Python (no libraries).  

# Dataset
data = list(range(1, 100001))

# Functions 

def mean(numbers):
    """Calculate mean (average)."""
    return sum(numbers) / len(numbers)


def median(numbers):
    """Calculate median."""
    n = len(numbers)
    sorted_nums = sorted(numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    else:
        return sorted_nums[mid]


def mode(numbers):
    """Calculate mode (can be multimodal)."""
    freq = {}
    for num in numbers:
        freq[num] = freq.get(num, 0) + 1
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]
    return modes


def variance(numbers):
    """Calculate variance."""
    m = mean(numbers)
    return sum((x - m) ** 2 for x in numbers) / len(numbers)


def std_deviation(numbers):
    """Calculate standard deviation."""
    return variance(numbers) ** 0.5


# Main Execution

if __name__ == "__main__":
    print("Dataset size:", len(data))
    print("First 20 values:", data[:20])  # preview only
    print("Mean:", mean(data))
    print("Median:", median(data))
    print("Mode:", mode(data))
    print("Variance:", variance(data))
    print("Standard Deviation:", std_deviation(data))
