text=input("enter the sentences =")
if text == "":
    print("text cannot be empty")
else:
    print("1.Count total characters, words, and sentences")
    print("2.Count vowels, consonants, digits, and special characters")
    print("3.Convert text to uppercase and lowercase")
    print("4.Check whether a specific word exists in the text")
    print("5.Find frequency of each word")
    print("6.Remove extra spaces from the text")
    ch=int(input("enter your choice = "))
    while True:
        match ch:
            case 1:
                ch=len(text)
                print(ch)
                word=len(text.split())
                print(word)
                sent=text.count(".")+text.count("!")+text.count("&")
                print(sent)
            case 2:
                count=0
                consonants=0
                dogits=0
                special=0
                for ch in text.lower():
                    if ch in('a','e','i','o','u'):
                        count+=1
                    else:
                        consonant +=1
                        print("total vowels = ",count)
                        print("title consonant = ",consonant)
                        for ch in text:
                            if ch.isdigit():
                                digit +=1
                                print("total special character = " ,special)
                                break
            case 3:
                print("text.upper")
                print("text.loweer")
                break
            case 4:
                word=input("enter a words = ")
                if word in text.split():
                    print(word,"found") 
                else:
                    print("not found")
                    break
            case 5:
                print(text.strip()) 
                break
            case 6:
                print("thank you visit for this project")
                break





    

          

