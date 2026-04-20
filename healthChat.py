import pandas as pd

# Load the data into the dataframe
df = pd.read_csv("health_data.csv")
# print(df)

print("Healthbot: Hello! How can I assist you with your health queries today?")


while True:
    #1. Get the user input and store the same into a variable
    user_text = input("\n You: ").lower()

    #2.Check if the user wants to exit the chat
    if user_text == "exit":
        print("Healthbot: Thank you for chatting with me. Stay healthy!")
        break

    #3. Create a variable that wil store the details structured in the csv file
    found_answer = False

    # come up with a loop that loops through the entire dataframe creayed before
    for index, row in df.iterrows():
        # clean up the keywords from the csv row
        keywords_list = str(row['Keywords']).split(',')

        # Below we check every keyword in that given row(Keywords)
        for word in keywords_list:
            clean_word = word.strip().lower()

            # If the keyword is inside of the user sentence
            if clean_word in user_text:
                print("Healthbot: ",  row["Response"])
                found_answer = True
                break  

        if found_answer:
            break

        #4. If we went through the entire/whole CSV file and never found any matc we need to display a message to the user
    if not found_answer:
        print("Healthbot: I'm sorry, I couldn't find an answer to your question. Please try asking something else or be more specific.")