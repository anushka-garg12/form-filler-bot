from playwright.async_api import Browser
from typing import Literal
from src.agent_state import AgentState


async def prompt_for_confirmation(browser: Browser) -> str:
    """
    Opens a new page in the browser to prompt the user for confirmation
    and waits for their decision.
    """
    html_content = """
    <div style="font-family: Arial, sans-serif; text-align: center; margin-top: 100px;">
        <h2>Human Confirmation Required</h2>
        <p>Please review the form. Do you want to submit it?</p>
        <button id="confirm-btn" style="padding: 10px 20px; font-size: 16px; margin: 10px; cursor: pointer;">Confirm</button>
        <button id="reject-btn" style="padding: 10px 20px; font-size: 16px; margin: 10px; cursor: pointer;">Reject</button>
        <script>
            new Promise(resolve => {
                document.getElementById('confirm-btn').addEventListener('click', () => {
                    resolve('confirm');
                });

                document.getElementById('reject-btn').addEventListener('click', () => {
                    resolve('reject');
                });
            });
        </script>
    </div>
    """

    prompt_page = await browser.new_page()
    await prompt_page.set_content(html_content)

    try:
        decision = await prompt_page.evaluate("""
            new Promise(resolve => {
                document.getElementById('confirm-btn').addEventListener('click', () => resolve('confirm'));
                document.getElementById('reject-btn').addEventListener('click', () => resolve('reject'));
            });
        """)

        await prompt_page.close()
        return decision

    except Exception as e:
        print(f"Error waiting for human input: {e}")
        await prompt_page.close()
        return "reject"


def decide_to_submit(state: AgentState) -> Literal["submit_form", "skip_submission"]:
    """Decides whether to submit the form based on human_decision."""
    if state['human_decision'] == 'confirm':
        return "submit_form"
    else:
        return "skip_submission"