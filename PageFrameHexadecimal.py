def hex_to_dec(hex_str):
  return int(hex_str, 16)

def dec_to_hex(dec_int):
  return "0x" + hex(dec_int)[2:].upper()

def get_physical_address(virtual_address, page_table, free_frames, page_size):
  virtual_address_dec = hex_to_dec(virtual_address)

  # Extract page number and offset
  page_number = virtual_address_dec // page_size
  offset = virtual_address_dec % page_size

  if page_number >= len(page_table):
      return "Invalid page number", None

  # Check if the page is in memory
  page_frame = page_table[page_number]
  page_fault = False
  if page_frame is None:
      page_fault = True
      if not free_frames:
          return "No free frames available", None
      page_frame = free_frames.pop(0)
      page_table[page_number] = page_frame

  # Calculate physical address
  physical_address = (page_frame * page_size) + offset
  return dec_to_hex(physical_address), page_fault

def main():
  # Get system configuration from user
  virtual_address_bits = int(input("Enter the number of bits for virtual addresses: "))
  physical_address_bits = int(input("Enter the number of bits for physical addresses: "))
  page_size = int(input("Enter the page size in bytes: "))

  # Calculate number of pages and frames
  num_pages = 2 ** (virtual_address_bits - len(bin(page_size)[2:]))
  num_frames = 2 ** (physical_address_bits - len(bin(page_size)[2:]))

  # Get free frames order
  free_frames_input = input("Enter the free page frames in order (comma-separated hexadecimal values, without '0x'): ")
  free_frames = [hex_to_dec(frame.strip()) for frame in free_frames_input.split(',')]

  # Get number of pages and page table entries
  num_pages = int(input("Enter the number of pages: "))
  page_table = []

  for i in range(num_pages):
      page_frame_input = input(f"Enter the page frame for page {i} (or '-' if not in memory, without '0x'): ")
      if page_frame_input == '-':
          page_table.append(None)
      else:
          page_table.append(hex_to_dec(page_frame_input))

  # Get virtual addresses from user
  virtual_addresses = []
  num_virtual_addresses = int(input("Enter the number of virtual addresses to convert: "))
  for i in range(num_virtual_addresses):
      virtual_address = input(f"Enter virtual address {i + 1} in hexadecimal (without '0x', e.g., 2A1): ")
      virtual_addresses.append(virtual_address)

  # Convert virtual addresses to physical addresses
  for virtual_address in virtual_addresses:
      physical_address, page_fault = get_physical_address(virtual_address, page_table, free_frames, page_size)
      if physical_address == "Invalid page number" or physical_address == "No free frames available":
          print(f"Virtual address {virtual_address} -> {physical_address}")
      else:
          print(f"Virtual address 0x{virtual_address} -> Physical address {physical_address}")
          if page_fault:
              print("  Page fault occurred. Assigned new page frame.")

  # Print the updated page table
  print("\nUpdated Page Table:")
  for i, frame in enumerate(page_table):
      if frame is None:
          print(f"Page {i}: -")
      else:
          print(f"Page {i}: {dec_to_hex(frame)}")

if __name__ == "__main__":
  main()
