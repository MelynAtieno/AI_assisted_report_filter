import json
from core.processor import process_report

def main():
    # Load the JSON data from the input.json file
    with open('input.json', 'r') as file:
        reports_data = json.load(file)

    # Process the report using the loaded data
    output = []

    for report in reports_data:
        processed_report = process_report(report)
        output.append(processed_report)

    # Save the ouput to the output.json file
    with open('output.json', 'w') as file:
        json.dump(output, file, indent=4)

    print("The report has been processed and saved to output.json")

if __name__ == "__main__":
    main()
