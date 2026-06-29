import json
import os
from playwright.sync_api import sync_playwright

class BrowserManager:
    """
    Handles the initialization and management of the browser instance 
    with stealth settings to emulate human behavior.
    """
    def __init__(self, config_path='Q:\\Projects\\FreeLLM\\earning_bot\\config\\settings.json'):
        self.config_path = config_path
        self.config = self._load_config()
        self.playwright = None
        self.browser = None
        self.context = None

    def _load_config(self):
        with open(self.config_path, 'r') as f:
            return json.load(f)

    def start_browser(self):
        """
        Launches a Chromium browser and creates a context with stealth-like properties.
        """
        if not self.playwright:
            self.playwright = sync_playwright().start()

        # Launching the browser
        # Headless is set based on config to allow for debugging or background operation
        self.browser = self.playwright.chromium.launch(
            headless=self.config['browser'].get('headless', False),
            args=['--disable-blink-features=AutomationControlled']
        )

        # Creating a context with a realistic user agent and viewport
        self.context = self.browser.new_context(
            user_agent=self.config['browser'].get('user_agent'),
            viewport={'width': 1920, 'height': 1080}
        )

        # Injecting a script to hide the webdriver property (Basic Stealth)
        self.context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        return self.context

    def close_browser(self):
        """
        Cleanly closes the browser and playwright instance.
        """
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

if __name__ == "__main__":
    # Basic test to ensure browser starts correctly
    try:
        manager = BrowserManager()
        context = manager.start_browser()
        print("Browser started successfully!")
        manager.close_browser()
        print("Browser closed successfully!")
    except Exception as e:
        print(f"Error starting browser: {e}")
