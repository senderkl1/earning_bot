import time
import logging
from .browser_manager import BrowserManager
from .data_annotation_handler import DataAnnotationHandler
from .task_processor import TaskProcessor

# Configure logging to file and console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler('Q:\\Projects\\FreeLLM\\earning_bot\\logs\\bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("BotOrchestrator")

class BotOrchestrator:
    """
    Coordinates the browser, platform handlers, and task processor 
    to autonomously earn money through RLHF tasks.
    """
    def __init__(self):
        self.browser_mgr = BrowserManager()
        self.processor = TaskProcessor()
        self.config = self.browser_mgr.config

    def run(self):
        logger.info("Starting the Earning Bot Orchestrator...")
        try:
            # 1. Initialize Browser
            context = self.browser_mgr.start_browser()
            page = context.new_page()

            # 2. Setup Platform Handler (Primary: DataAnnotation)
            handler = DataAnnotationHandler(page, self.config)
            
            # Note: In a real run, login would happen here
            # handler.login()

            while True:
                logger.info("Checking for available tasks...")
                if handler.check_for_tasks():
                    logger.info("Tasks found! Starting processing loop.")
                    
                    while handler.check_for_tasks():
                        # Fetch task details
                        task_data = handler.fetch_task_details()
                        
                        # Process using LLM brain
                        result = self.processor.process_task(task_data)
                        
                        # Submit the response
                        handler.submit_response(result)
                        logger.info("Task completed and submitted.")
                else:
                    wait_time = self.config['platforms']['dataannotation'].get('check_interval_seconds', 600)
                    logger.info(f"No tasks available. Sleeping for {wait_time} seconds...")
                    time.sleep(wait_time)

        except KeyboardInterrupt:
            logger.info("Bot stopped by user.")
        except Exception as e:
            logger.error(f"Critical error in main loop: {e}", exc_info=True)
        finally:
            self.browser_mgr.close_browser()
            logger.info("Browser closed. Orchestrator shut down.")

if __name__ == "__main__":
    orchestrator = BotOrchestrator()
    orchestrator.run()
