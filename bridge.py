#покажет текст в консоли
class Consol: 
    def show(self, text):
        print (text)

#покажет тескст в отдельном txt файле
class File:
    def show (self, text):
        with open ("log.txt", "a") as f:
            f.write(text + "\n")

class Text:
    def __init__(self, output):
        self.output = output

    def draw (self, text):
        self.output.show (text)

def main():
    text = Text(Consol())
    text.draw ("Покажет в консоли")

    text.output = File()
    text.draw ("Покажет в файле")

if __name__ == "__main__":
    main()    