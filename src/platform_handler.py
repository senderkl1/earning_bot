from abc import ABC, abstractmethod
from playwright.sync_api import Page

class BasePlatformHandler(ABC):
    """
    Abstract base class for all AI training platforms.
    Ensures a consistent interface for login, task discovery, and submission.
    """
    def __init__(self, page: Page, config: dict):
        self.page = page
        self.config = config

    @abstractmethod
    def login(self):
        """Handle the platform-specific login process."""
        pass

    @abstractmethod
    def check_for_tasks(self) -> bool:
        """Check if there are available tasks. Returns True if tasks exist."""
        pass

    @abstractmethod
    def fetch_task_details(self) -> dict:
        """Extract the content of the current task to be processed by the LLM."""
        pass

    @abstractmethod
    def submit_response(self, response: str):
        """Submit the generated response back to the platform."""
        pass

    # --- Helper Methods for Browser Interaction ---

    def wait_and_click(self, selector: str, timeout=10000):
        """Wait for an element and click it."""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.click(selector)

    def wait_and_fill(self, selector: str, text: str, timeout=10000):
        """Wait for an input and fill it with text."""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.fill(selector, text)

    def get_element_text(self, selector: str, timeout=10000) -> str:
        """Wait for an element and return its inner text."""
        self.page.wait_for_selector(selector, timeout=timeout)
        return self.page.inner_text(selector)
