import csv
import requests


def main():
    # Read NYTimes Covid Database
    download = requests.get(
        "https://raw.githubusercontent.com/nytimes/covid-19-data/master/us-states.csv"
    )
    decoded_content = download.content.decode("utf-8")
    file = decoded_content.splitlines()
    # print(file[0])
    reader = csv.DictReader(file)

    # Construct 14 day lists of new cases for each states
    new_cases = calculate(reader)

    # Create a list to store selected states
    states = []
    print("Choose one or more states to view average COVID cases.")
    print("Press enter when done.\n")

    while True:
        state = input("State: ")

        if state in new_cases:
            states.append(state)
            print(new_cases[state])        
        elif len(state) == 0:
            break
        else:
            print("Sorry, input Error")

    print(f"\nSeven-Day Averages")

    # Print out 7-day averages for this week vs last week
    comparative_averages(new_cases, states)


# TODO: Create a dictionary to store 14 most recent days of new cases by state
def calculate(reader):
    state_list = []
    new_cases = dict()
    prev_cases = dict()
    data = list(reader)
    
    for i in data:
        now_state = i["state"]
        if(now_state not in state_list):
            # print(now_state)
            state_list.append(now_state)
            new_cases[now_state] = {"state":now_state, "number":[int(i["cases"])]}
            prev_cases[now_state] = {"state":now_state, "number":int(i["cases"])}

        today = int(i["cases"]) - prev_cases[now_state]["number"]
        prev_cases[now_state]["number"] = int(i["cases"])
        if len(new_cases[now_state]["number"]) == 14:
            new_cases[now_state]["number"].pop(0)
        new_cases[now_state]["number"].append(today)

    # print(new_cases)        

    # print(len(state_list) - len(new_cases))

    return new_cases


# TODO: Calculate and print out seven day average for given state
def comparative_averages(new_cases, states):
    for i in states:
        index=0
        f_total = 0
        l_total = 0
        for j in new_cases[i]["number"]:
            if(index<7):
                f_total+=j
            else:
                l_total += j
            index+=1
        print("In state",i,", average cases in recent 7 days =",l_total/7,", ","decrease"if (f_total>l_total) else "increase",abs(1-(l_total / f_total))*100,"%")

main()
