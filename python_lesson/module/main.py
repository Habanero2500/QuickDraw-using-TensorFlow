#module : 1 fichier de fonctions 
#Package : plusieurs modules 

import requests

if __name__ == '__main__' :
    test = requests.get("https://google.fr")
    print(test)
    print(test.content)

