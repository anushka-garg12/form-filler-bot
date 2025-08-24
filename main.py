import asyncio
from playwright.async_api import async_playwright
from langgraph.graph import StateGraph, END, START

# Import the refactored modules
from src.agent_state import AgentState
from src.agent_nodes import read_csv_node, fill_form_node, human_review_node, submit_form_node, skip_submission_node, \
    end_node
from src.helpers import decide_to_submit


# --- Main function to build and run the graph ---
async def main():
    # Read the Google Form URL from a separate file
    try:
        with open("config.txt", "r") as f:
            GOOGLE_FORM_URL = f.read().strip()
    except FileNotFoundError:
        print("Error: config.txt not found. Please create it and add your Google Form URL.")
        return

    CSV_FILE_PATH = "data.csv"

    # We need to run Playwright within the main function to manage its context
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # Build the LangGraph
        builder = StateGraph(AgentState)

        # Define the entry point from START to the first node
        builder.add_edge(START, "read_csv")

        builder.add_node("read_csv", read_csv_node)
        builder.add_node("fill_form", fill_form_node)
        builder.add_node("human_review", human_review_node)
        builder.add_node("submit_form", submit_form_node)
        builder.add_node("skip_submission", skip_submission_node)
        builder.add_node("end_session", end_node)

        # Set the entry point of the graph
        builder.add_edge("read_csv", "fill_form")
        builder.add_edge("fill_form", "human_review")

        # Conditional logic based on human input
        builder.add_conditional_edges(
            "human_review",
            decide_to_submit,
            {
                "submit_form": "submit_form",
                "skip_submission": "skip_submission"
            }
        )

        # After submission or skipping, loop back to check for more data
        # This conditional edge determines if we're done or need to fill another form
        def continue_or_end(state: AgentState):
            if state['current_index'] < len(state['data_to_process']):
                return "fill_form"
            else:
                return "end_session"

        builder.add_conditional_edges("submit_form", continue_or_end)
        builder.add_conditional_edges("skip_submission", continue_or_end)
        builder.add_edge("end_session", END)

        # Compile the graph
        graph = builder.compile()

        # Run the graph with initial state
        initial_state = {
            'form_url': GOOGLE_FORM_URL,
            'csv_path': CSV_FILE_PATH,
            'data_to_process': None,
            'current_index': 0,
            'human_decision': '',
            'page': page,
            'browser': browser
        }

        # Run the graph. This will trigger the nodes sequentially.
        # The graph will pause at `human_review_node` waiting for your input.
        async for step in graph.astream(initial_state):
            pass  # The nodes handle all the logic themselves


if __name__ == "__main__":
    asyncio.run(main())