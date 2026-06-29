from .platform_handler import BasePlatformHandler
from playwright.sync_api import Page
import logging

class DataAnnotationHandler(BasePlatformHandler):
    """
    Concrete implementation for the DataAnnotation.tech platform.
    Handles navigation, task discovery, and response submission.
    """
    def __init__(self, page: Page, config: dict):
        super().__init__(page, config)
        self.logger = logging.getLogger("DataAnnotationHandler")
        # Selectors are defined here; in a production bot, these would be in settings.json
        self.selectors = {
            "login_email": "input[name='email']",
            "login_pass": "input[name='password']",
            "login_submit": "button[type='submit']",
            "task_card": ".task-card",
            "prompt_text": ".prompt-content",
            "response_options": ".response-option",
            "submit_btn": "button.submit-task"
        }

    def login(self):
        """
        Navigates to the login page and attempts to sign in.
        Credentials should be provided via environment variables for security.
        """
        self.logger.info("Attempting to login to DataAnnotation...")
        self.page.goto(self.config['platforms']['dataannotation']['url'])
        
        # Note: Actual credentials would be fetched from a secure store/env var
        # self.wait_and_fill(self.selectors['login_email'], os.getenv('DA_EMAIL'))
        # self.wait_and_fill(self.selectors['login_pass'], os.getenv('DA_PASS'))
        # self.wait_and_click(self.selectors['login_submit'])
        
        self.logger.info("Login sequence executed (Placeholders used for credentials).")

    def check_for_tasks(self) -> bool:
        """
        Checks the dashboard for any available task cards.
        """
        try:
            self.page.wait_for_selector(self.selectors['task_card'], timeout=5000)
            return True
        except:
            self.logger.info("No tasks currently available on the dashboard.")
            return False

    def fetch_task_details(self) -> dict:
        """
        Extracts prompt and responses from the active task page.
        """
        prompt = self.get_element_text(self.selectors['prompt_text'])
        # Assuming multiple response options are available for comparison
        options = self.page.locator(self.selectors['response_options']).all_inner_texts()
        
        return {
            "prompt": prompt,
            "options": options
        }

    def submit_response(self, response: str):
        """
        Submits the finalized evaluation/text to the platform.
        """
        # Logic to select the best option or fill a text area based on LLM output
        # For simplicity, this fills a generic submission field if applicable
        self.wait_and_fill(".response-textarea", response)
        self.wait_and_click(self.selectors['submit_btn'])
        self.logger.info("Task response submitted successfully.")
