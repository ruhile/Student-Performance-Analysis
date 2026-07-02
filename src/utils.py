import os

def title(text):
    print("="*50)
    print(text)
    print("="*50)

def setup_directories():
    """
    Ensure output directories (processed data, images) exist.
    """
    directories = [
        r"c:\Users\acer\Desktop\python\Day28\Student-Performance-Analysis\data\processed",
        r"c:\Users\acer\Desktop\python\Day28\Student-Performance-Analysis\images"
    ]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
