from os import getcwd
from os import system
from os import mkdir
from os.path import exists

# For Windows
#path = getcwd().replace('\\','/')

# For linux
path = getcwd()
fpath = path+'/GLogs/'

def checkForDir():
    checkd = exists(fpath)

    if checkd == True:
        print(f'\n~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        print(f'~#~ ./GLogs/ Dir Exists ~#~')
        print(f'~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    else:
        print(f'\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        print(f'~#~ Creating Dir ./GLogs ~#~')
        print(f'~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        mkdir(fpath)

def LogAnswers(question, outfile, model, response):
    checkForDir()
    checkf = exists(fpath+outfile)

    if checkf == True:
        outf = open(fpath+outfile,"a")
        outf.write(question)
        outf.write(f"\n\n{model}: {response.text}")
        outf.write(f"\n\n{response.prompt_feedback}")
        outf.close()
    else:
        outf = open(fpath+outfile,"x")
        outf.write(question)
        outf.write(f"\n\n{model}: {response.text}")
        outf.write(f"\n\n{response.prompt_feedback}")
        outf.close()


""" Will using powershell create problems? """
def showLogs():
    checkForDir()
    print(system(f'powershell Get-ChildItem -LiteralPath {fpath}'))
