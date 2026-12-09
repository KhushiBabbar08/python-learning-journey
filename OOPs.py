# ===========================================================================
# TOPIC: MODULES AND PACKAGES
# ===========================================================================
# BRIEF:
#   - MODULE  : any single .py file. Its code is reused with `import`.
#   - PACKAGE : a FOLDER of modules (regular packages contain an __init__.py).
#   - Import styles:
#       import module                 -> module.function()
#       from module import function   -> function()
#       from package.module import x  -> import from inside a package
#   - Importing runs the file. Top-level prints in Comphrehensions.py also appear here.
#   - Put test code under:  if __name__ == "__main__":  so it only runs when the file is run directly.
#
# EXAMPLE (below): imports addition() from Comphrehensions.py and calls addition(9, 10)
# ===========================================================================

#Module is basically a file

from Comphrehensions import addition

#import Comphrehensions

#print(Comphrehensions.addition(9,10))

print(addition(9,10))   #prints 19 (after the prints from Comphrehensions.py)

#Package is a folder that contains one or more modules(Python files basically)
#from folder.package1 import file1, file2 <- Basic Syntax
#Example package layout:
#   mypkg/
#       __init__.py
#       maths.py          (def addition(a, b): ...)
#   Usage:  from mypkg.maths import addition
