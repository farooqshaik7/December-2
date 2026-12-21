#   'r' -- open for reading(default)
#   'w' -- open for writing, truncating the file first
#   'x' -- create a new file and open it for writing
#   'a' -- open for writing, appending to the end of the file if it exists
#   'b' -- binary mode
#   't' -- test mode
#   '+' -- open a disk file for updating(reading and writing)
#   'r+' -- used for reading and writing(it won't truncate) and will be over written
#     but in 'w+' it will truncate


#
                    #   For Reading   #


# f = open("//home/farooq/December/day2.py", "r")
# # data = f.read(5)
# # print(data)
# f.readline()
# f.readline()
# line3 = f.readline()     ##### this code is used to print only line 3 because writing 
# print(line3)             ######          "f.readline()" twice skips line 1 and 2 and 
#                         ######               prints line 3
# f.close()


#



                   #  For Writing   #


#

# s = open("//home/farooq/December/day2.py", "a")
# # s.write("This will completely change the data or over written this.")
# # f.close()   
# s.write("\n\nAdds the data at the last line or appends at the last line.")
# s.close()

#


#  With syntax   #


# with open("//home/farooq/December/day2.py", "r") as a:
#     data = a.read()
#     print(data)


#



      # Deleting a file   #

    
import os
os.remove('/home/farooq/December-2/dayy55.py')