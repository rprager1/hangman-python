#Reshi Prager hangman program
#I hereby certify that this program is solely the result of my own work and is 
#in compliance with the Academic Integrity policy of the course syllabus and the 
#academic integrity policy of the CS department.

#import needed modules
import Draw
import random

#wordList reads words from a file and returns a list of uppercase words between 
#5 and 8 characters long
def wordList():
    #create an empty answer list
    words = []
    #open file of dictionary words
    fin = open("words_alpha.txt")
    #for each word in the file
    for line in fin:
        #get each word on its own 
        word = line.strip()
        #if the length of the word is between 5 and 8
        if len(word) >= 5 and len(word) <= 8:
            #append that word in uppercase to the answer list 
            words.append(word.upper())
    #close file        
    fin.close()
    #return list of words
    return words

#drawBoard draws the gameboard with the title, avaialable letters, guessed 
#letters, hangman figure, and the correct message
def drawBoard(errors, usedLetters, guess, target):
    #Clear the canvas
    Draw.clear() 
    #Draw hangman title by inserting image as gif and adding words underneath 
    Draw.picture("hangman.gif", 350, 10)
    Draw.string("CAN YOU GUESS THE WORD?", 460, 150)
    #Call drawGuess
    drawGuess(guess)
    #Call drawAvailableLetters 
    drawAvailableLetters(usedLetters)
    #Call drawMan
    drawMan(errors)
    #Call messages (to display message) 
    messages(errors, guess, target)
    #Show canvas
    Draw.show()

#play game reacts to the user's input and updates variables including guess, 
#then redraws the board 
def playGame(errors, usedLetters, guess, target):
  #while errors is less than 6, and still empty positions in guess
    while errors < 6 and "" in guess:
        #if the user pressed a key
        if Draw.hasNextKeyTyped():
            #get the key and turn it to uppercase
            key = Draw.nextKeyTyped().upper()
            #if the key is a letter and key is not in usedLetters 
            if key in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' and key not in usedLetters:
            #append key to usedLetters
                usedLetters += key
                #define count in this function by calling fillGuess
                count = fillGuess(key, guess, target)
                #if filled 0 positions (count = 0), increment error
                if count == 0:
                    errors += 1          
        #Call drawBoard(errors, usedLetters, guess)
        drawBoard(errors, usedLetters, guess, target)            

#fillGuess fills in the letter chosen if it is in the target word and returns
#the number of positions filled                      
def fillGuess(key, guess, target):
    #set count to 0
    count = 0 
    #loop through the target word
    for i in range(len(target)):
        #if that position in target equals the key
        if target[i] == key:
            #set that position in guess to the key and increment count
            guess[i] = key
            count += 1        
    #return count            
    return count

#drawGuess draws blank lines for each letter in the target word, or if the 
#letter corresponding to that position has been guessed it will draw that letter
def drawGuess(guess):
    #initialize x and y
    x = 300
    y = 500
    #for each position of guess
    for i in range(len(guess)):
        #if position is empty draw a line at the x,y coordinates
        if guess[i] == "":
            Draw.line(x, y, x+30, y)
        #otherwise, draw that letter at the x,y coordinates
        else:
            Draw.string(guess[i], x + 15, y - 25)
        #increment x for proper spacing    
        x += 45

#drawAvailableLetters draws all the letters of the alphabet on the bottom of the 
#game board and places a slash through the letters that were already guessed       
def drawAvailableLetters(usedLetters):
    #initialize x
    x = 20
    #for each letter of the alphabet
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        #draw the letter at x,y coordinate
        Draw.string(letter, x, 550)
        #if the letter is in usedLetters draw a slash through it
        if letter in usedLetters:
            Draw.line(x + 2, 575, x + 12, 545)  
        #increment x for proper spacing
        x += 30

#drawman draws the gallows always and additional parts of the hangman figure as 
#errors increase               
def drawMan(errors):
    #if errors is greater or equal to 0, draw the gallows
    if errors >= 0:
        Draw.filledRect(50, 350, 250, 20)
        Draw.filledRect(125, 25, 20, 325)
        Draw.filledRect(125, 20, 240, 20)
        Draw.line(350, 30, 350, 85)        

    #if errors are greater than 0, draw the head
    if errors > 0:
        Draw.oval(300, 90, 100, 100)
    
    #if errors are greater than 1, draw the body
    if errors > 1:
        Draw.line(350, 190, 350, 300)
    
    #if errors are greater than 2, draw the right arm 
    if errors > 2: 
        Draw.line(350, 230, 400, 200)
    
    #if errors are greater than 3, draw the left arm
    if errors > 3:
        Draw.line(350, 230, 300, 200)
    
    #if errors are greater than 4, draw the right leg 
    if errors > 4:
        Draw.line(350, 300, 390, 350)
    
    #if errors are greater than 5, draw the left leg 
    if errors > 5:
        Draw.line(350, 300, 310, 350)

#messages displays a specific message depending on the stage of the game               
def messages(errors, guess, target):
    #if there are no blanks left in the word, display message YAY! YOU WON!
    if "" not in guess:
        Draw.string("YAY! YOU WON!", 350, 600)
    #if they used all of their errors display the losing message
    elif errors > 5:
        Draw.string("Sorry, you lost. Try again. Also, the word was " + target\
                    + "!", 150, 600)
    #otherwise display the message 'type a letter' for them to play game   
    else:
        Draw.string("Type a letter", 350, 600)    
        
def main():
    #set canvas size
    Draw.setCanvasSize(800, 800)
    #set background color
    Draw.setBackground(Draw.LIGHT_GRAY)
    #set font, font size and make font bold
    Draw.setFontFamily('Courier')
    Draw.setFontSize(14)
    Draw.setFontBold(True)   
    #possible words
    words = wordList()
    #use random to chose word
    target = random.choice(words)
    #initialize  variables  
    errors = 0
    usedLetters = ""
    guess = [""] * len(target)
    #Call drawBoard
    drawBoard(errors, usedLetters, guess, target)
    #call playGame
    playGame(errors, usedLetters, guess, target)
main()