# System Analysis Tool - Quick Reference

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the analysis
python main.py
```

## 📊 What It Analyzes

### System Overview
- ✅ Operating System & Version
- ✅ Computer Name & Uptime
- ✅ Admin Privileges Status

### Hardware
- ✅ CPU (Cores, Frequency, Usage)
- ✅ RAM (Total, Used, Available)
- ✅ Disk Drives (All partitions with usage)
- ✅ Battery Status (if laptop)

### Network
- ✅ Network Interfaces
- ✅ IP Addresses
- ✅ Network I/O Statistics

### Software & Security
- ✅ Installed Programs
- ✅ Startup Programs
- ✅ Running Processes
- ✅ Windows Defender Status
- ✅ Firewall Status
- ✅ UAC Status

## 📁 Output Files

The tool generates timestamped reports:

**JSON Report** (Machine-readable)
```
system_analysis_YYYYMMDD_HHMMSS.json
```

**Text Report** (Human-readable)
```
system_analysis_YYYYMMDD_HHMMSS.txt
```

## 🎯 Key Features

### 1. Admin Privilege Support
- Optionally requests admin rights for complete access
- Can run without admin (limited features)

### 2. Comprehensive Coverage
```
✓ System Information
✓ CPU Analysis
✓ Memory Analysis
✓ Disk Analysis
✓ Network Analysis
✓ Process Monitoring
✓ Software Inventory
✓ Security Audit
✓ Environment Variables
```

### 3. Multiple Output Formats
- Console summary (quick overview)
- JSON file (for automation/scripts)
- Text file (detailed human-readable report)

## 📋 Sample Console Output

```
============================================================
FULL SYSTEM ANALYSIS TOOL
============================================================

[*] Analyzing system information...
[*] Analyzing CPU...
[*] Analyzing memory...
[*] Analyzing disk drives...
[*] Analyzing network...
[*] Analyzing processes...

============================================================
ANALYSIS SUMMARY
============================================================

[SYSTEM]
  OS: Windows 10
  Computer: DESKTOP-FP47N19
  Uptime: 0.2 hours

[CPU]
  Cores: 4 physical, 4 logical
  Frequency: 3401.0 MHz
  Usage: 7.4%

[MEMORY]
  Total: 15.96 GB
  Used: 7.62 GB (47.8%)
  Available: 8.34 GB

[DISK]
  C:\: 162.12/222.94 GB (72.7%)
  D:\: 54.59/465.76 GB (11.7%)

[PROCESSES]
  Total: 207
  Top memory consumer: Discord.exe
```

## 💡 Use Cases

1. **System Diagnostics** - Identify bottlenecks
2. **Security Audit** - Check security settings
3. **Inventory Management** - Document software
4. **Performance Monitoring** - Track resource usage
5. **Troubleshooting** - Gather system info
6. **Documentation** - Save system configuration

## ⚡ Pro Tips

- Run as admin for complete data
- Generate JSON for automation
- Generate text for documentation
- Compare reports over time
- Use for IT support tickets
- Include in security audits

## 🔧 Requirements

- Windows 7+
- Python 3.6+
- psutil library

---

**Made with ❤️ for system administrators**
