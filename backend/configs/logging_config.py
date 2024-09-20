# logging_config.py
import logging
import sys
import traceback
import os

class TruncateFormatter(logging.Formatter):
    def format(self, record):
        # Original message format including function name and line number
        original_message = super().format(record)
        
        # Extracting message and metadata
        base_message = record.getMessage()
        
        # Truncate the message if it exceeds 300 characters
        if len(base_message) > 300:
            truncated_message = base_message[:300] + "....[TRUNCATED]"
            record.msg = truncated_message
            record.args = ()  # Reset the args since we have altered the message
        
        # Extract parent folder name, filename, line number, and function name
        parent_folder = os.path.basename(os.path.dirname(record.pathname))
        function_line_file = f"{parent_folder}/{record.filename}:{record.lineno} - {record.funcName}"
        
        # Reformat the message after truncation
        formatted_message = super().format(record)
        
        # Ensure the formatted message ends with parent folder, filename, line number, and function name
        return f"{formatted_message} - {function_line_file}"

# Configure the root logger
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')

# Create a custom logger
logger = logging.getLogger(__name__)

# Create handlers
console_handler = logging.StreamHandler()
file_handler = logging.FileHandler('app.log')

# Set levels for handlers
console_handler.setLevel(logging.INFO)
file_handler.setLevel(logging.ERROR)

# Create formatters and add them to the handlers
console_format = TruncateFormatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_format = TruncateFormatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

console_handler.setFormatter(console_format)
file_handler.setFormatter(file_format)

# Add handlers to the logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# Optional: Disable propagation to avoid double logging if the root logger is used elsewhere
logger.propagate = False

# Extra: Capture uncaught exceptions to log them as errors
def log_exception(exc_type, exc_value, exc_tb):
    logger.error("Uncaught exception", exc_info=(exc_type, exc_value, exc_tb))

# Set the custom exception handler
sys.excepthook = log_exception