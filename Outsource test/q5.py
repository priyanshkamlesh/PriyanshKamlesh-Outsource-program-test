"""Create a File Reader System: (5 Marks)
• Ask user to enter a filename
• Try to open and read the file
• If file not found → print 'File does not exist!'
• If file is empty → print 'File is empty!'
• If success → print total number of lines in file
• Add finally block → print 'Operation complete!'"""

class InvalidFileError(Exception):
    pass

class EmptyFileError(Exception):
    pass

try:
    file_name = input("Enter file name : ")
    f = open(file_name, "r")
    file = f.read()
    print(file)

    if len(file) == 0 :
        print("File is empty")
    else :
        print("Total number of lines" , len(file))
except FileNotFoundError as ife:
    print("File does not exist" , ife)
except EmptyFileError as efe :
    print("EmptyFileError" , efe)
finally:
    print("File Reader system successfully build")