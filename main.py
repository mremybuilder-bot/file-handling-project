import os
def create_file(filename):
   with open(filename, 'w') as f:
       f.write('Hello, my name is Jacob\n')
   print(f"File {filename} created successfully.")
def read_file(filename):
   with open(filename, 'r') as f:
       contents = f.read()
   print(contents)
def append_file(filename, text):
   with open(filename, 'a') as f:
       f.write(text)
   print(f"Text appended to file {filename} successfully.")
def rename_file(filename, new_filename):
   os.rename(filename, new_filename)
   print(f"File {filename} renamed to {new_filename} successfully.")
def delete_file(filename):
   os.remove(filename)
   print(f"File {filename} deleted successfully.")
if __name__ == '__main__':
   filename = "example.txt"
   new_filename = "new_example.txt"
   create_file(filename)
   read_file(filename)
   read_file(filename)
   rename_file(filename, new_filename)
   read_file(new_filename)
   delete_file(new_filename)