shopList = []
endList = False

while not endList:
  userInput = input("Enter List Item: ")
  if userInput == "exit" or userInput == "e":
    endList = True
  elif userInput in shopList:
    print("Item already in List!")
  else:
    shopList.append(userInput)
else:
  if len(shopList) < 1:
    print("1) Beer. Just Beer.")
  else:
    sortedList = sorted(shopList)
    for index in range(len(sortedList)):
      print(f"{index + 1}) {sortedList[index]}")