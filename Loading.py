import os


def get_terminal_size():
    """
    Get the current terminal width in columns.
    Returns 80 if the terminal size cannot be determined (e.g. output redirected).
    """
    try:
        return os.get_terminal_size().columns
    except OSError:
        return 80

def ft_tqdm(lst: range) -> None:
    """
    Mimics the tqdm progress bar functionality.
    Args:
        lst: An iterable (typically a range) to iterate over
    Yields:
        Elements from the iterable while displaying a progress bar
    """
    total = len(lst)
    bar_length = get_terminal_size() - 30
    for i, elem in enumerate(lst, 1):
        # Calculate percentage
        percentage = int((i / total) * 100)
        # Calculate filled length of the bar
        filled = int((i / total) * bar_length)
        # Create the progress bar
        bar = '█' * filled + '░' * (bar_length - filled)
        # Format the output
        output = f"{percentage}%|{bar}|{i}/{total}\r"
        # Write to stderr (like tqdm does) to avoid interfering with stdout
        os.write(2, output.encode())
        yield elem
    # Print newline at the end to finish the progress bar
    os.write(2, b'\n')
