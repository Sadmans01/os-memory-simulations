# Define functions to get user input and convert to float
def get_float_input(prompt):
    return float(input(prompt))

# Get user input
print("Memory Access Time (EMAT) for a demand-paging system")
access_transfer_time_ms = get_float_input("Enter the avg access & transfer time (ms): ")
access_time_per_memory_access_us = get_float_input("Enter access time per mem access (us): ")
percentage_associative_memory = get_float_input("Enter % accesses in associative memory: ")
percentage_page_fault = get_float_input("Enter % accesses causing page fault: ")

# Convert percentages to probabilities
prob_associative_memory = percentage_associative_memory / 100
prob_not_associative_memory = 1 - prob_associative_memory
prob_page_fault = (percentage_page_fault / 100) * prob_not_associative_memory
prob_page_table = prob_not_associative_memory - prob_page_fault

# Convert access and transfer time from milliseconds to microseconds
time_page_fault = access_transfer_time_ms * 1000  # in microseconds

# Calculate the time for accessing through the page table
time_page_table = 2 * access_time_per_memory_access_us  # two memory accesses for page table

# Time to access if in associative memory
time_associative_memory = access_time_per_memory_access_us  # in microseconds

# Calculate the effective memory access time
emat = (prob_associative_memory * time_associative_memory) + \
       (prob_page_table * time_page_table) + \
       (prob_page_fault * time_page_fault)

# Function to prompt user to press 'Y' before continuing
def wait_for_user():
    while input("Press 'Y' to continue: ").strip().upper() != 'Y':
        pass

# Output the detailed steps and effective memory access time
print("\n--- Detailed Calculation Steps ---")
wait_for_user()
print("1. Probability of accessing associative memory: {:.2f}".format(prob_associative_memory))
wait_for_user()
print("2. Time to access if in associative memory: {} microseconds".format(time_associative_memory))
wait_for_user()
print("3. Probability of accessing through the page table: {:.2f}".format(prob_page_table))
wait_for_user()
print("4. Time to access through the page table: {} microseconds".format(time_page_table))
wait_for_user()
print("5. Probability of page fault: {:.2f}".format(prob_page_fault))
wait_for_user()
print("6. Time to handle a page fault: {} microseconds".format(time_page_fault))
wait_for_user()

print("\n--- Effective Memory Access Time Calculation ---")
wait_for_user()
print("EMAT = (Probability of associative memory * Time if in associative memory) +")
print("       (Probability of page table access * Time for page table access) +")
print("       (Probability of page fault * Time for page fault)")
wait_for_user()
print("EMAT = ({:.2f} * {}) +".format(prob_associative_memory, time_associative_memory))
print("       ({:.2f} * {}) +".format(prob_page_table, time_page_table))
print("       ({:.2f} * {})".format(prob_page_fault, time_page_fault))
wait_for_user()
print("EMAT = {:.2f} microseconds".format(emat))
