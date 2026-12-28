# CircuitPython script for TI-84 Plus CE to calculate maximum acceptable page-fault rate

def main():
    # User inputs
    service_page_fault_empty_or_not_modified_ms = float(input("Enter the time to service a page fault (empty frame or not modified) in milliseconds: "))
    service_page_fault_modified_ms = float(input("Enter the time to service a page fault (modified page) in milliseconds: "))
    memory_access_time_ns = float(input("Enter the memory-access time in nanoseconds: "))
    modified_page_probability = float(input("Enter the percentage of time a page to be replaced is modified (e.g., enter 70 for 70%): ")) / 100
    effective_access_time_ns = float(input("Enter the maximum effective access time in nanoseconds: "))

    # Convert milliseconds to nanoseconds
    service_page_fault_empty_or_not_modified_ns = service_page_fault_empty_or_not_modified_ms * 1000000
    service_page_fault_modified_ns = service_page_fault_modified_ms * 1000000

    # Calculate the expected page fault service time
    E_page_fault_service_time_ns = (modified_page_probability * service_page_fault_modified_ns +
                                    (1 - modified_page_probability) * service_page_fault_empty_or_not_modified_ns)

    # Calculate maximum acceptable page-fault rate
    max_page_fault_rate = (effective_access_time_ns - memory_access_time_ns) / E_page_fault_service_time_ns

    # Print results with detailed steps
    print("Step-by-step calculation:")
    print("1. Memory Access Time (ns): {:.0f}".format(memory_access_time_ns))
    print("2. Service Page Fault (Empty or Not Modified) (ms): {:.0f}".format(service_page_fault_empty_or_not_modified_ms))
    print("   Converted to nanoseconds: {:.0f}".format(service_page_fault_empty_or_not_modified_ns))
    print("3. Service Page Fault (Modified) (ms): {:.0f}".format(service_page_fault_modified_ms))
    print("   Converted to nanoseconds: {:.0f}".format(service_page_fault_modified_ns))
    print("4. Probability that a page is modified: {:.2f}".format(modified_page_probability))
    print("5. Expected Page Fault Service Time (ns): ")
    print("   = (Probability of Modified Page * Service Time for Modified Page) + (Probability of Not Modified Page * Service Time for Not Modified Page)")
    print("   = ({:.2f} * {:.0f}) + ({:.2f} * {:.0f})".format(modified_page_probability, service_page_fault_modified_ns, 1 - modified_page_probability, service_page_fault_empty_or_not_modified_ns))
    print("   = {:.0f}".format(E_page_fault_service_time_ns))
    print("6. Maximum Acceptable Page-Fault Rate: ")
    print("   = (Effective Access Time - Memory Access Time) / Expected Page Fault Service Time")
    print("   = ({:.0f} - {:.0f}) / {:.0f}".format(effective_access_time_ns, memory_access_time_ns, E_page_fault_service_time_ns))
    print("   = {:.10f}".format(max_page_fault_rate))

# Run the main function
main()
