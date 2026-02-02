# Automated Amadeus Command Execution and Response Extraction Using Selenium
This Python script automates interactions with the Amadeus Selling Platform using Selenium WebDriver. It logs into the platform using an existing Chrome user profile, reads a list of commands from a text file, executes them sequentially, and captures the system responses.

The script includes logic to:

Handle different response scenarios such as invalid records, missing data, and restricted transactions

Skip unnecessary commands based on response patterns

Store valid responses in a date-based output file

Measure total execution time for performance tracking
