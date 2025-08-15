Job Application Kit - MCP Server
An MCP (Model Context Protocol) server that helps automate job application processes by reading job data and generating tailored application materials.
 Features

Job Management: Read and search through job applications from Excel files
Company Search: Find specific jobs by company name
MCP Integration: Seamlessly works with Claude Desktop
Easy Setup: Simple installation and configuration

Current Functionality
Available Tools

list_jobs(Company_name: str)

Search for jobs by company name
Returns formatted job details including title, description, application date, and status
Example: Search for "Apple" jobs


test_server()

Simple connectivity test
Confirms MCP server is running properly



Installation
Prerequisites

Python 3.10+
UV package manager
Claude Desktop

Setup Steps

Clone the repository
bashgit clone <your-repo-url>
cd job-application-kit

Install dependencies
bashuv add mcp[cli] pandas openpyxl fastmcp

Create your job data file

Create job.xlsx in the project directory
Include columns: Company, Job_Title, Job_Description, Application_Date, Status


Install MCP server
bashuv run mcp install server.py

Restart Claude Desktop

Excel File Format
Your job.xlsx file should have these columns:
CompanyJob_TitleJob_DescriptionApplication_DateStatusGoogleSoftware EngineerPython developer for cloud services2024-01-15AppliedMicrosoftBackend DeveloperNode.js and database experience needed2024-01-10InterviewAppleiOS DeveloperSwift and UIKit experience required2024-01-12Rejected
Usage Examples
Once installed and connected to Claude Desktop, you can:
Ask Claude: "Show me jobs for Google"
Result: Displays Google job details from your Excel file

Ask Claude: "Test server"
Result: Confirms server connection is working
Project Structure
job-application-kit/
├── server.py          # Main MCP server code
├── job.xlsx           # Your job application data
├── README.md          # This file
└── requirements.txt   # Python dependencies (if using pip)
Development
Current Architecture

Backend: Python with pandas for data processing
Protocol: MCP (Model Context Protocol) for Claude integration
Data Storage: Excel files (.xlsx format)
Framework: FastMCP for simplified server creation

Adding New Features
The server is designed to be easily extensible. New tools can be added using the @mcp.tool() decorator.
Roadmap
Planned Features (Coming Soon)

 Cover Letter Generation: Auto-generate tailored cover letters
 PDF Export: Convert cover letters to PDF format
 Application Packages: Bundle cover letter + resume into ZIP files
 Application Tracking: Log and track application history
 Template Management: Multiple cover letter templates
 CSV Support: Read job data from CSV files
 Database Integration: SQLite for advanced data management

Future Enhancements

 Web interface for job management
 Email integration for sending applications
 Job board API integration
 Advanced analytics and reporting
 Multi-format resume support

🐛 Troubleshooting
Common Issues
Server not connecting to Claude Desktop:

Ensure Claude Desktop is restarted after installation
Check that the MCP server is properly installed with uv run mcp install server.py

"No matching job found" errors:

Check for extra spaces in company names in your Excel file
Ensure company names match exactly (case-insensitive search supported)

Excel file not found:

Verify job.xlsx is in the same directory as server.py
Check file permissions and format

Debug Mode
The server includes debug logging. Check Claude Desktop's debug log for detailed error messages.
Contributing
This project is actively being developed. Contributions, suggestions, and feedback are welcome!
Development Setup

Fork the repository
Create a feature branch
Make your changes
Test with your own job data
Submit a pull request

License
This project is open source. Feel free to use, modify, and distribute as needed.
 Acknowledgments

Built using the Model Context Protocol (MCP)
Powered by FastMCP for simplified server development
Data processing with pandas
