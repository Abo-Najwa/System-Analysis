# System Analysis Tool v0.1.0

**Author:** xsayfex  
**License:** MIT  
**Version:** 0.1.0

---

A comprehensive Python-based system analysis and diagnostic tool for Windows systems. This tool collects detailed information about hardware, software, network, security, and performance metrics.

## Features

### 🔍 System Information
- **Operating System Details**: Windows version, build number, release ID
- **Computer Information**: Hostname, uptime, boot time
- **User Information**: Current users and login sessions
- **Admin Status**: Privilege elevation support

### 🖥️ Hardware Analysis
- **CPU Information**:
  - Physical and logical core count
  - Current and maximum frequency
  - Per-core usage statistics
  - Overall CPU utilization

- **Memory Analysis**:
  - Total, available, and used RAM
  - Memory usage percentage
  - Swap/Virtual memory statistics

- **Disk Information**:
  - All disk partitions with usage stats
  - Read/write statistics
  - Filesystem information
  - Free space monitoring

- **Battery Status** (for laptops):
  - Battery percentage
  - Charging status
  - Estimated time remaining

### 🌐 Network Information
- Network interfaces with IP addresses
- Network I/O statistics
- Bytes sent/received
- Packet statistics
- Network errors and drops

### 📊 Process Analysis
- Total running processes
- Top memory-consuming processes
- Top CPU-consuming processes
- Process details (PID, name, user, resource usage)

### 🔒 Security Information
- Windows Defender status
- Firewall configuration
- UAC (User Account Control) status
- Startup programs analysis

### 📦 Software Information
- Installed software list (from registry)
- Software versions
- Startup programs
- Environment variables

## Installation

1. **Clone or download this repository**

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   The tool requires:
   - `psutil` - For system and process utilities

## Usage

### Basic Usage

Run the tool:
```bash
python main.py
```

### Admin Privileges

For complete system access, run with administrator privileges:
1. Right-click Command Prompt or PowerShell
2. Select "Run as Administrator"
3. Navigate to the tool directory
4. Run `python main.py`

Alternatively, the tool can request elevation automatically when started.

### Interactive Menu

When you run the tool, it will:

1. **Check Admin Status**: Prompt for elevation if not running as admin
2. **Perform Analysis**: Systematically analyze all system components
3. **Display Summary**: Show key system metrics in the console
4. **Generate Reports**: Option to save detailed reports in:
   - **JSON format**: Machine-readable structured data
   - **Text format**: Human-readable report
   - **Both formats**: For comprehensive documentation

### Output Files

Reports are saved with timestamps:
- `system_analysis_YYYYMMDD_HHMMSS.json` - JSON format
- `system_analysis_YYYYMMDD_HHMMSS.txt` - Text format

## Credits

**Created by:** xsayfex  
**Version:** 0.1.0  
**License:** MIT

This tool is provided as-is for system administration and diagnostic purposes.

---

© 2025 xsayfex - All rights reserved
