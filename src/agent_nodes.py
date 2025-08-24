import asyncio
import pandas as pd
from typing import Literal
from .agent_state import AgentState
from .helpers import prompt_for_confirmation


async def read_csv_node(state: AgentState) -> AgentState:
    """Reads a CSV file into a pandas DataFrame."""
    print("Agent: Reading data from the CSV file...")
    try:
        df = pd.read_csv(state['csv_path'])
        print(f"Agent: Found {len(df)} rows to process.")
        return {**state, 'data_to_process': df, 'current_index': 0}
    except FileNotFoundError:
        print(f"Error: CSV file not found at {state['csv_path']}")
        return {**state, 'data_to_process': pd.DataFrame(), 'current_index': -1}


async def fill_form_node(state: AgentState) -> AgentState:
    """
    Fills a Google Form with data from the current row using Playwright.
    """
    try:
        print(f"\nAgent: Processing row {state['current_index'] + 1}...")

        # Get the current row of data
        row_data = state['data_to_process'].iloc[state['current_index']]
        print("Agent: Data for this row:", row_data.to_dict())

        # Use the page object from the state
        page = state['page']

        # Navigate to the form URL
        await page.goto(state['form_url'])

        # Fill the form fields based on your CSV columns.
        await page.get_by_label("Name").fill(row_data['Name'])
        await page.get_by_label("E-mail").fill(row_data['E-mail'])
        await page.get_by_label("Are you aware of Large Language Models (LLMs)?").fill(
            row_data['Are you aware of Large Language Models (LLMs)?'])
        await page.get_by_label("Have you used Generative AI for creative tasks?").fill(
            row_data['Have you used Generative AI for creative tasks?'])
        await page.get_by_label("What are some AI tools that you have used?").fill(
            row_data['What are some AI tools that you have used?'])
        await page.get_by_label("What is your opinion on the future of AI in daily life?").fill(
            row_data['What is your opinion on the future of AI in daily life?'])

        print("Agent: Form filled with data.")
        # Add a short delay here to allow you to see the filled form
        await asyncio.sleep(10)

    except Exception as e:
        print(f"An error occurred while filling the form. The locator for a field may be incorrect: {e}")
    finally:
        print("Agent: Pausing for human review...")

    return state


async def human_review_node(state: AgentState) -> AgentState:
    """Pauses the graph to ask for human confirmation via a browser pop-up."""
    print("\n--- HUMAN IN THE LOOP ---")
    print("The agent has filled the form. Please review the browser window.")

    # Call the new function to get the human's decision from a browser pop-up
    decision = await prompt_for_confirmation(state['browser'])

    # Pass the human's decision back into the state
    return {**state, 'human_decision': decision}


async def submit_form_node(state: AgentState) -> AgentState:
    """Submits the form if the human confirmed."""
    print("Agent: Submitting the form...")
    page = state['page']

    await page.get_by_role("button", name="Submit").click()

    # Add a short delay to allow the form to process the submission
    await asyncio.sleep(3)

    print(f"Agent: Form for row {state['current_index'] + 1} submitted successfully!")

    return {**state, 'current_index': state['current_index'] + 1}


async def skip_submission_node(state: AgentState) -> AgentState:
    """Skips submission and moves to the next row."""
    print("Agent: Submission rejected by human. Skipping to the next row.")
    return {**state, 'current_index': state['current_index'] + 1}


async def end_node(state: AgentState) -> AgentState:
    """A node to mark the end of the process and close the browser."""
    print("\nAgent: All records processed. Workflow finished.")
    await state['browser'].close()
    return state