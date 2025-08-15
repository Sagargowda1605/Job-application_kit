# Job Application Kit - MCP Server

An MCP (Model Context Protocol) server that helps automate job application processes by reading job data and generating tailored application materials.

## 🚀 Features

- **Job Management**: Read and search through job applications from Excel files
- **Company Search**: Find specific jobs by company name
- **MCP Integration**: Seamlessly works with Claude Desktop
- **Easy Setup**: Simple installation and configuration

## 📋 Current Functionality

### Available Tools

1. **`list_jobs(Company_name: str)`**
   - Search for jobs by company name
   - Returns formatted job details including title, description, application date, and status
   - Example: Search for "Apple" jobs

2. **`test_server()`**
   - Simple connectivity test
   - Confirms MCP server is running properly

## 🛠️ Installation

### Prerequisites
- Python 3.10+
- UV package manager
- Claude Desktop

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd job-application-kit
   ```

2. **Install dependencies**
   ```bash
   uv add mcp[cli] pandas openpyxl fastmcp
   ```

3. **Create your job data file**
   - Create `job.xlsx` in the project directory
   - Include columns: Company, Job_Title, Job_Description, Application_Date, Status

4. **Install MCP server**
   ```bash
   uv run mcp install server.py
   ```

5. **Restart Claude Desktop**

## 📊 Excel File Format

Your `job.xlsx` file should have these columns:

| Company | Job_Title | Job_Description | Application_Date | Status |
|---------|-----------|-----------------|------------------|---------|
| Google | Software Engineer | Python developer for cloud services | 2024-01-15 | Applied |
| Microsoft | Backend Developer | Node.js and database experience needed | 2024-01-10 | Interview |
| Apple | iOS Developer | Swift and UIKit experience required | 2024-01-12 | Rejected |

## 🎯 Usage Examples

Once installed and connected to Claude Desktop, you can:

```
Ask Claude: "Show me jobs for Google"
Result: Displays Google job details from your Excel file

Ask Claude: "Test server"
Result: Confirms server connection is working
```

## 🏗️ Project Structure

```
job-application-kit/
├── server.py          # Main MCP server code
├── job.xlsx           # Your job application data
├── README.md          # This file
└── requirements.txt   # Python dependencies (if using pip)
```

## 🔧 Development

### Current Architecture
- **Backend**: Python with pandas for data processing
- **Protocol**: MCP (Model Context Protocol) for Claude integration
- **Data Storage**: Excel files (.xlsx format)
- **Framework**: FastMCP for simplified server creation

### Adding New Features
The server is designed to be easily extensible. New tools can be added using the `@mcp.tool()` decorator.

## 🚧 Roadmap

### Planned Features (Coming Soon)
- [ ] **Cover Letter Generation**: Auto-generate tailored cover letters
- [ ] **PDF Export**: Convert cover letters to PDF format
- [ ] **Application Packages**: Bundle cover letter + resume into ZIP files
- [ ] **Application Tracking**: Log and track application history
- [ ] **Template Management**: Multiple cover letter templates
- [ ] **CSV Support**: Read job data from CSV files
- [ ] **Database Integration**: SQLite for advanced data management

### Future Enhancements
- [ ] Web interface for job management
- [ ] Email integration for sending applications
- [ ] Job board API integration
- [ ] Advanced analytics and reporting
- [ ] Multi-format resume support

## 🐛 Troubleshooting

### Common Issues

**Server not connecting to Claude Desktop:**
- Ensure Claude Desktop is restarted after installation
- Check that the MCP server is properly installed with `uv run mcp install server.py`

**"No matching job found" errors:**
- Check for extra spaces in company names in your Excel file
- Ensure company names match exactly (case-insensitive search supported)

**Excel file not found:**
- Verify `job.xlsx` is in the same directory as `server.py`
- Check file permissions and format

### Debug Mode
The server includes debug logging. Check Claude Desktop's debug log for detailed error messages.

## 🤝 Contributing

This project is actively being developed. Contributions, suggestions, and feedback are welcome!

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with your own job data
5. Submit a pull request

## 📝 License

This project is open source. Feel free to use, modify, and distribute as needed.

## 🙏 Acknowledgments

- Built using the [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- Powered by [FastMCP](https://github.com/jlowin/fastmcp) for simplified server development
- Data processing with [pandas](https://pandas.pydata.org/)

---

**Current Status**: ✅ Basic job reading and searching functionality working  
**Next Milestone**: Cover letter generation and PDF export  
**Version**: 0.1.0 (MVP - Minimum Viable Product)
