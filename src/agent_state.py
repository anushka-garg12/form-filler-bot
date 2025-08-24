from typing import TypedDict
from playwright.async_api import Page, Browser
import pandas as pd


class AgentState(TypedDict):
    """
    Represents the state of our agentic workflow.

    Attributes:
        form_url: The URL of the Google Form.
        csv_path: The file path to the CSV data.
        data_to_process: A pandas DataFrame containing the data.
        current_index: The index of the row currently being processed.
        human_decision: The human's decision ('confirm' or 'reject').
        page: The Playwright Page object for browser interaction.
        browser: The Playwright Browser object.
    """
    form_url: str
    csv_path: str
    data_to_process: pd.DataFrame
    current_index: int
    human_decision: str
    page: Page
    browser: Browser