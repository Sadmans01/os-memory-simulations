# Function to get user input
def get_user_input():
    num_strings = int(input("Enter the number of page reference strings: "))
    page_reference_strings = []
    for i in range(num_strings):
        string = input(f"Enter page reference string {i + 1} (comma-separated): ")
        page_reference_strings.append([int(x) for x in string.split(',')])
    num_frames = int(input("Enter the number of frames: "))
    return page_reference_strings, num_frames

# Function to simulate FIFO page replacement algorithm
def fifo_page_replacement(pages, frames):
    page_faults = 0
    memory = []
    for page in pages:
        if page not in memory:
            page_faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)
        print(f"FIFO Step - Page: {page}, Memory: {memory}")
    return page_faults

# Function to simulate LRU page replacement algorithm
def lru_page_replacement(pages, frames):
    page_faults = 0
    memory = []
    page_stack = []
    for page in pages:
        if page not in memory:
            page_faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                lru_page = page_stack.pop(0)
                memory.remove(lru_page)
                memory.append(page)
        else:
            page_stack.remove(page)
        page_stack.append(page)
        print(f"LRU Step - Page: {page}, Memory: {memory}, Stack: {page_stack}")
    return page_faults

# Function to simulate Optimal page replacement algorithm
def optimal_page_replacement(pages, frames):
    page_faults = 0
    memory = []
    for i, page in enumerate(pages):
        if page not in memory:
            page_faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                future_uses = []
                for page_in_memory in memory:
                    if page_in_memory in pages[i:]:
                        future_uses.append(pages[i:].index(page_in_memory))
                    else:
                        future_uses.append(float('inf'))
                memory.pop(future_uses.index(max(future_uses)))
                memory.append(page)
        print(f"Optimal Step - Page: {page}, Memory: {memory}")
    return page_faults

# Main function
def main():
    page_reference_strings, num_frames = get_user_input()
    for i, pages in enumerate(page_reference_strings):
        print(f"\nProcessing page reference string {i + 1}: {pages}")

        input("Press Enter to continue to FIFO algorithm...")
        fifo_faults = fifo_page_replacement(pages, num_frames)
        print(f"FIFO Faults: {fifo_faults}")

        input("Press Enter to continue to LRU algorithm...")
        lru_faults = lru_page_replacement(pages, num_frames)
        print(f"LRU Faults: {lru_faults}")

        input("Press Enter to continue to Optimal algorithm...")
        optimal_faults = optimal_page_replacement(pages, num_frames)
        print(f"Optimal Faults: {optimal_faults}")

        if i < len(page_reference_strings) - 1:
            cont = input("Press Y to continue to the next string, or any other key to exit: ")
            if cont.lower() != 'y':
                break

# Run the main function
if __name__ == "__main__":
    main()
