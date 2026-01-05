from champClass import Champion


def fileReader():
    file = open("loldleSolver/champList.csv", "r")
    fileChampionList = []

    for line in file:
        line = line.strip()
        lineParts = line.split(",")
        champion = Champion(lineParts[0], lineParts[1], lineParts[2], lineParts[3], lineParts[4], lineParts[5], lineParts[6], lineParts[7])
        fileChampionList.append(champion)

    file.close()
    return fileChampionList

def bubbleSort(cList):
    n = len(cList)
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if cList[j].releaseYear > cList[j+1].releaseYear:
                cList[j], cList[j+1] = cList[j+1], cList[j]
                swapped = True
        if not swapped:
            break
    return cList


def champSort(cList, userChoice, userInput):
    championSortList = cList
    newChampList = []

    if userChoice == 1:
        for s in range(len(championSortList)):
            if userInput.lower() != championSortList[s].gender.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 2:
        for s in range(len(championSortList)):
            if userInput.lower() not in championSortList[s].positions.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 3:
        for s in range(len(championSortList)):
            if userInput.lower() not in championSortList[s].species.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 4:
        for s in range(len(championSortList)):
            if userInput.lower() != championSortList[s].resource.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 5:
        for s in range(len(championSortList)):
            if userInput.lower() not in championSortList[s].rangeType.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 6:
        for s in range(len(championSortList)):
            if userInput.lower() not in championSortList[s].regions.lower():
                newChampList.append(championSortList[s])
    elif userChoice == 7:
        newChampList = bubbleSort(championSortList)
        pos = 0

        if userInput.lower() == "higher":
            higherInput = input("Floor: ")
            
            for num in range(len(newChampList)):
                if int(higherInput) < int(newChampList[num].releaseYear):
                    pos = num
                    break
            del newChampList[:pos]
            return newChampList
        elif userInput.lower() == "lower":
            lowerInput = input("Roof: ")
            for num in range(len(newChampList)):
                if int(lowerInput) < int(newChampList[num].releaseYear):
                    pos = num
                    break
            del newChampList[pos-1:]
            return newChampList

    return newChampList      
    
    
    
def main():
    completeChampList = fileReader()
    choosingUserInput = int(input("Press 1, for Gender\tPress 2, for Position(s)\nPress 3, Species\tPress 4, for Resource\tPress 5, for Range type\nPress 6, for Region(s)\tPress 7, for Release year\tPress 8 to print list\nPress 0, to terminate\n"))
    if choosingUserInput != 0:
            sortingUserInput = input("What do you want to remove from the list?: ")
    while choosingUserInput != 0:
        tempChampList = champSort(completeChampList, choosingUserInput, sortingUserInput)
        
        choosingUserInput = int(input("Press 1, for Gender\tPress 2, for Position(s)\nPress 3, Species\tPress 4, for Resource\tPress 5, for Range type\nPress 6, for Region(s)\tPress 7, for Release year\tPress 8 to print list\nPress 0, to terminate\n"))
        
        completeChampList = tempChampList
        
        if choosingUserInput == 8:
            printList = bubbleSort(completeChampList)
            for champs in printList:
                print(champs)
            choosingUserInput = int(input("Press 1, for Gender\tPress 2, for Position(s)\nPress 3, Species\tPress 4, for Resource\tPress 5, for Range type\nPress 6, for Region(s)\tPress 7, for Release year\tPress 8 to print list\nPress 0, to terminate\n"))
        if choosingUserInput != 0:
            sortingUserInput = input("What do you want to remove from the list?: ")

    for c in completeChampList:
        print(c)

main()