import wikipedia

print("=== Information Search Bot ===")

while True:
    query = input("Enter text to search (type exit to quit): ")
    
    if query.lower() == "exit":
        print("Bot closed")
        break
    
    try:
        result = wikipedia.summary(query, sentences=3)
        
        print("\nInformation Found:")
        print(result)
        print()
        
    except wikipedia.exceptions.DisambiguationError:
        print("More than one result found. Be more specific.")
        
    except wikipedia.exceptions.PageError:
        print("No information found.")
        
    except Exception as e:
        print("Error:", e)