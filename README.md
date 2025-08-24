Google Forms Agentic Filler
This project automates the process of filling out a Google Form using data from a CSV file. It uses Playwright to control a browser, a LangGraph state machine for workflow, and includes a "human-in-the-loop" step to confirm each form submission via a pop-up.

Project Structure
main.py: The entry point for the application. It orchestrates the workflow and imports the core components from the src directory.

requirements.txt: Lists the Python dependencies required to run the project.

data.csv: A sample CSV file with the data to be used for filling the form. You should replace this with your own data.

config.txt: A plain text file to store the Google Form URL.

.gitignore: Specifies which files and folders Git should ignore.

README.md: This file, which explains the project and how to run it.

src/: A directory containing the core Python modules.

__init__.py: An empty file that makes src a Python package.

agent_state.py: Defines the AgentState object used to manage the workflow.

agent_nodes.py: Contains all the individual agent functions (nodes) for the state machine.

helpers.py: Contains utility functions like the browser-based confirmation pop-up.

Getting Started
Follow these steps to set up and run the project locally.

1. Clone the Repository (or create the files)
First, set up your project directory.

mkdir form-filler-project
cd form-filler-project

Next, create the src subdirectory:

mkdir src

Then, copy the contents from each of the provided Canvas documents into their corresponding files within this directory.

2. Install Dependencies
You need to have Python and pip installed.

Use the requirements.txt file to install all the necessary libraries.

pip install -r requirements.txt

You'll also need to install the browser drivers for Playwright.

playwright install

3. Configure the Form URL
Open the config.txt file and replace the sample URL with the public URL of your Google Form.

4. Prepare Your Data
Open the data.csv file and replace the sample data with your own. Ensure that the column headers in your CSV file exactly match the field labels on your Google Form. The current labels are: Name, E-mail, Are you aware of Large Language Models (LLMs)?, Have you used Generative AI for creative tasks?, What are some AI tools that you have used?, and What is your opinion on the future of AI in daily life?.

5. Run the Script
Once everything is set up, you can run the main script from your terminal:

python main.py

The script will launch a browser window, fill out the form for the first record, and pause for your confirmation via a pop-up. You can either Confirm to submit the form or Reject to skip to the next record.