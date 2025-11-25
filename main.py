#!/usr/bin/env python3
"""
Full System Analysis Tool
=========================
Comprehensive system analysis and diagnostic tool for Windows systems.
Collects detailed information about hardware, software, network, security, and performance.

Author: xsayfex
Version: 0.1.0
License: MIT
"""

import sys
import os
import platform
import subprocess
import socket
import psutil
import json
import datetime
from ctypes import *
from pathlib import Path
from typing import Dict, List, Any
import winreg





class StaticAnalysis:
    def __init__(slef):
        self.results= {}
        self.timestamp = datetime.datetime.now().isoformat()
        self.analysis_version = '1.0.0'

    # make tool read binary strings
    def read_binary_strings(self, file_path: str) -> List[str]:
        try:
            with open(file_path, 'rb') as f:
                return f.read().decode('utf-8', errors='ignore').splitlines()
        except Exception as e:
            return f"Error: {str(e)}"



class SystemAnalyzer:
    """Comprehensive system analysis tool"""
    
    def __init__(self):
        self.results = {
            'timestamp': datetime.datetime.now().isoformat(),
            'analysis_version': '0.1.0',
            'author': 'xsayfex',
            'tool_name': 'System Analysis Tool'
        }
        self.is_admin = self.check_admin()
        
    def check_admin(self) -> bool:
        """Check if script is running with admin privileges"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            return False
    
    def request_admin(self):
        """Request admin privileges"""
        if not self.is_admin:
            print("[!] Requesting administrator privileges for full system access...")
            try:
                ctypes.windll.shell32.ShellExecuteW(
                    None, "runas", sys.executable, " ".join(sys.argv), None, 1
                )
                sys.exit(0)
            except Exception as e:
                print(f"[!] Failed to elevate privileges: {e}")
                print("[!] Some features may be limited")
    
    def run_command(self, cmd: str, shell: bool = True) -> str:
        """Execute system command and return output"""
        try:
            result = subprocess.run(
                cmd, 
                shell=shell, 
                capture_output=True, 
                text=True, 
                timeout=30
            )
            return result.stdout.strip()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_system_info(self) -> Dict[str, Any]:
        """Gather basic system information"""
        print("[*] Analyzing system information...")
        
        uname = platform.uname()
        boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
        
        return {
            'system': uname.system,
            'node_name': uname.node,
            'release': uname.release,
            'version': uname.version,
            'machine': uname.machine,
            'processor': uname.processor,
            'boot_time': boot_time.isoformat(),
            'uptime_hours': round((datetime.datetime.now() - boot_time).total_seconds() / 3600, 2),
            'is_admin': self.is_admin,
            'python_version': platform.python_version()
        }
    
    def get_cpu_info(self) -> Dict[str, Any]:
        """Gather CPU information"""
        print("[*] Analyzing CPU...")
        
        cpu_freq = psutil.cpu_freq()
        
        return {
            'physical_cores': psutil.cpu_count(logical=False),
            'total_cores': psutil.cpu_count(logical=True),
            'max_frequency_mhz': round(cpu_freq.max, 2) if cpu_freq else None,
            'current_frequency_mhz': round(cpu_freq.current, 2) if cpu_freq else None,
            'cpu_usage_percent': psutil.cpu_percent(interval=1),
            'per_core_usage': psutil.cpu_percent(interval=1, percpu=True)
        }
    
    def get_memory_info(self) -> Dict[str, Any]:
        """Gather memory information"""
        print("[*] Analyzing memory...")
        
        vm = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        return {
            'total_gb': round(vm.total / (1024**3), 2),
            'available_gb': round(vm.available / (1024**3), 2),
            'used_gb': round(vm.used / (1024**3), 2),
            'percentage': vm.percent,
            'swap_total_gb': round(swap.total / (1024**3), 2),
            'swap_used_gb': round(swap.used / (1024**3), 2),
            'swap_percentage': swap.percent
        }
    
    def get_disk_info(self) -> Dict[str, Any]:
        """Gather disk information"""
        print("[*] Analyzing disk drives...")
        
        partitions = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                partitions.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'filesystem': partition.fstype,
                    'total_gb': round(usage.total / (1024**3), 2),
                    'used_gb': round(usage.used / (1024**3), 2),
                    'free_gb': round(usage.free / (1024**3), 2),
                    'percentage': usage.percent
                })
            except PermissionError:
                continue
        
        io = psutil.disk_io_counters()
        
        return {
            'partitions': partitions,
            'io_stats': {
                'read_gb': round(io.read_bytes / (1024**3), 2),
                'write_gb': round(io.write_bytes / (1024**3), 2),
                'read_count': io.read_count,
                'write_count': io.write_count
            } if io else None
        }
    
    def get_network_info(self) -> Dict[str, Any]:
        """Gather network information"""
        print("[*] Analyzing network...")
        
        # Get hostname and IP
        hostname = socket.gethostname()
        try:
            ip_address = socket.gethostbyname(hostname)
        except:
            ip_address = "Unable to resolve"
        
        # Network interfaces
        interfaces = []
        for interface_name, interface_addresses in psutil.net_if_addrs().items():
            addresses = []
            for address in interface_addresses:
                addresses.append({
                    'family': str(address.family),
                    'address': address.address,
                    'netmask': address.netmask,
                    'broadcast': address.broadcast
                })
            interfaces.append({
                'name': interface_name,
                'addresses': addresses
            })
        
        # Network IO
        net_io = psutil.net_io_counters()
        
        return {
            'hostname': hostname,
            'ip_address': ip_address,
            'interfaces': interfaces,
            'io_stats': {
                'bytes_sent_gb': round(net_io.bytes_sent / (1024**3), 2),
                'bytes_recv_gb': round(net_io.bytes_recv / (1024**3), 2),
                'packets_sent': net_io.packets_sent,
                'packets_recv': net_io.packets_recv,
                'errors_in': net_io.errin,
                'errors_out': net_io.errout,
                'drops_in': net_io.dropin,
                'drops_out': net_io.dropout
            }
        }
    
    def get_process_info(self) -> Dict[str, Any]:
        """Gather process information"""
        print("[*] Analyzing processes...")
        
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent']):
            try:
                pinfo = proc.info
                processes.append({
                    'pid': pinfo['pid'],
                    'name': pinfo['name'],
                    'user': pinfo['username'],
                    'cpu_percent': round(pinfo['cpu_percent'], 2) if pinfo['cpu_percent'] else 0,
                    'memory_percent': round(pinfo['memory_percent'], 2) if pinfo['memory_percent'] else 0
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Sort by memory usage
        processes.sort(key=lambda x: x['memory_percent'], reverse=True)
        
        return {
            'total_processes': len(processes),
            'top_memory_consumers': processes[:10],
            'top_cpu_consumers': sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:10]
        }
    
    def get_windows_info(self) -> Dict[str, Any]:
        """Gather Windows-specific information"""
        print("[*] Analyzing Windows information...")
        
        info = {}
        
        # Windows version from registry
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
            info['product_name'] = winreg.QueryValueEx(key, "ProductName")[0]
            info['current_build'] = winreg.QueryValueEx(key, "CurrentBuild")[0]
            try:
                info['display_version'] = winreg.QueryValueEx(key, "DisplayVersion")[0]
            except:
                pass
            try:
                info['release_id'] = winreg.QueryValueEx(key, "ReleaseId")[0]
            except:
                pass
            winreg.CloseKey(key)
        except Exception as e:
            info['registry_error'] = str(e)
        
        # System info using systeminfo command
        systeminfo = self.run_command("systeminfo")
        
        return {
            'registry_info': info,
            'systeminfo': systeminfo[:500] + "..." if len(systeminfo) > 500 else systeminfo
        }
    
    def get_installed_software(self) -> List[Dict[str, str]]:
        """Get list of installed software"""
        print("[*] Analyzing installed software...")
        
        software_list = []
        
        # Check both 32-bit and 64-bit registry locations
        registry_paths = [
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
            r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"
        ]
        
        for path in registry_paths:
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path)
                for i in range(winreg.QueryInfoKey(key)[0]):
                    try:
                        subkey_name = winreg.EnumKey(key, i)
                        subkey = winreg.OpenKey(key, subkey_name)
                        
                        try:
                            name = winreg.QueryValueEx(subkey, "DisplayName")[0]
                            try:
                                version = winreg.QueryValueEx(subkey, "DisplayVersion")[0]
                            except:
                                version = "Unknown"
                            
                            software_list.append({
                                'name': name,
                                'version': version
                            })
                        except:
                            pass
                        
                        winreg.CloseKey(subkey)
                    except:
                        continue
                winreg.CloseKey(key)
            except Exception as e:
                continue
        
        # Remove duplicates
        unique_software = {sw['name']: sw for sw in software_list}
        
        return sorted(list(unique_software.values()), key=lambda x: x['name'])[:50]  # Top 50
    
    def get_startup_programs(self) -> List[str]:
        """Get startup programs"""
        print("[*] Analyzing startup programs...")
        
        startup_programs = []
        
        # Check registry startup locations
        startup_paths = [
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run",
            r"SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce"
        ]
        
        for hive in [winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER]:
            for path in startup_paths:
                try:
                    key = winreg.OpenKey(hive, path)
                    for i in range(winreg.QueryInfoKey(key)[1]):
                        try:
                            name, value, _ = winreg.EnumValue(key, i)
                            startup_programs.append(f"{name}: {value}")
                        except:
                            continue
                    winreg.CloseKey(key)
                except:
                    continue
        
        return startup_programs
    
    def get_security_info(self) -> Dict[str, Any]:
        """Gather security information"""
        print("[*] Analyzing security settings...")
        
        return {
            'windows_defender_status': self.run_command("powershell Get-MpComputerStatus"),
            'firewall_status': self.run_command("netsh advfirewall show allprofiles state"),
            'uac_enabled': self.check_uac_enabled()
        }
    
    def check_uac_enabled(self) -> bool:
        """Check if UAC is enabled"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System"
            )
            value = winreg.QueryValueEx(key, "EnableLUA")[0]
            winreg.CloseKey(key)
            return bool(value)
        except:
            return False
    
    def get_environment_variables(self) -> Dict[str, str]:
        """Get environment variables"""
        print("[*] Analyzing environment variables...")
        return dict(os.environ)
    
    def get_battery_info(self) -> Dict[str, Any]:
        """Get battery information (if applicable)"""
        print("[*] Analyzing battery...")
        
        if not hasattr(psutil, "sensors_battery"):
            return {'available': False}
        
        battery = psutil.sensors_battery()
        if battery is None:
            return {'available': False}
        
        return {
            'available': True,
            'percent': battery.percent,
            'plugged_in': battery.power_plugged,
            'time_left_minutes': round(battery.secsleft / 60, 2) if battery.secsleft != psutil.POWER_TIME_UNLIMITED else "Unlimited"
        }
    
    def get_users(self) -> List[Dict[str, Any]]:
        """Get user information"""
        print("[*] Analyzing users...")
        
        users = []
        for user in psutil.users():
            users.append({
                'name': user.name,
                'terminal': user.terminal,
                'host': user.host,
                'started': datetime.datetime.fromtimestamp(user.started).isoformat()
            })
        
        return users
    
    def analyze(self) -> Dict[str, Any]:
        """Run complete system analysis"""
        print("\n" + "="*60)
        print("FULL SYSTEM ANALYSIS TOOL v0.1.0")
        print("Made by: xsayfex")
        print("="*60)
        
        if not self.is_admin:
            print("[!] WARNING: Not running as administrator")
            print("[!] Some features may be limited")
            response = input("\n[?] Request admin privileges? (y/n): ").strip().lower()
            if response == 'y':
                self.request_admin()
        
        print(f"\n[*] Starting comprehensive system analysis...")
        print(f"[*] Admin privileges: {'Yes' if self.is_admin else 'No'}")
        print()
        
        # Collect all information
        self.results['system_info'] = self.get_system_info()
        self.results['cpu_info'] = self.get_cpu_info()
        self.results['memory_info'] = self.get_memory_info()
        self.results['disk_info'] = self.get_disk_info()
        self.results['network_info'] = self.get_network_info()
        self.results['process_info'] = self.get_process_info()
        self.results['windows_info'] = self.get_windows_info()
        self.results['installed_software'] = self.get_installed_software()
        self.results['startup_programs'] = self.get_startup_programs()
        self.results['security_info'] = self.get_security_info()
        self.results['environment_variables'] = self.get_environment_variables()
        self.results['battery_info'] = self.get_battery_info()
        self.results['users'] = self.get_users()
        
        return self.results
    
    def generate_report(self, output_format: str = 'json'):
        """Generate analysis report"""
        print("\n" + "="*60)
        print("GENERATING REPORT")
        print("="*60)
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'json':
            filename = f"system_analysis_{timestamp}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False)
            print(f"\n[+] JSON report saved: {filename}")
        
        elif output_format == 'text':
            filename = f"system_analysis_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*60 + "\n")
                f.write("FULL SYSTEM ANALYSIS REPORT v0.1.0\n")
                f.write("Made by: xsayfex\n")
                f.write("="*60 + "\n\n")
                f.write(f"Generated: {self.results['timestamp']}\n")
                f.write(f"Admin Privileges: {self.is_admin}\n\n")
                
                for section, data in self.results.items():
                    if section in ['timestamp', 'analysis_version']:
                        continue
                    f.write(f"\n{'='*60}\n")
                    f.write(f"{section.upper().replace('_', ' ')}\n")
                    f.write(f"{'='*60}\n")
                    f.write(json.dumps(data, indent=2, ensure_ascii=False))
                    f.write("\n")
            
            print(f"\n[+] Text report saved: {filename}")
        
        return filename
    
    def print_summary(self):
        """Print analysis summary to console"""
        print("\n" + "="*60)
        print("ANALYSIS SUMMARY")
        print("="*60)
        
        sys_info = self.results.get('system_info', {})
        cpu_info = self.results.get('cpu_info', {})
        mem_info = self.results.get('memory_info', {})
        disk_info = self.results.get('disk_info', {})
        proc_info = self.results.get('process_info', {})
        
        print(f"\n[SYSTEM]")
        print(f"  OS: {sys_info.get('system')} {sys_info.get('release')}")
        print(f"  Computer: {sys_info.get('node_name')}")
        print(f"  Uptime: {sys_info.get('uptime_hours')} hours")
        
        print(f"\n[CPU]")
        print(f"  Cores: {cpu_info.get('physical_cores')} physical, {cpu_info.get('total_cores')} logical")
        print(f"  Frequency: {cpu_info.get('current_frequency_mhz')} MHz")
        print(f"  Usage: {cpu_info.get('cpu_usage_percent')}%")
        
        print(f"\n[MEMORY]")
        print(f"  Total: {mem_info.get('total_gb')} GB")
        print(f"  Used: {mem_info.get('used_gb')} GB ({mem_info.get('percentage')}%)")
        print(f"  Available: {mem_info.get('available_gb')} GB")
        
        print(f"\n[DISK]")
        for partition in disk_info.get('partitions', []):
            print(f"  {partition['device']}: {partition['used_gb']}/{partition['total_gb']} GB ({partition['percentage']}%)")
        
        print(f"\n[PROCESSES]")
        print(f"  Total: {proc_info.get('total_processes')}")
        print(f"  Top memory consumer: {proc_info.get('top_memory_consumers', [{}])[0].get('name', 'N/A')}")
        
        print("\n" + "="*60)


def main():
    """Main entry point"""
    analyzer = SystemAnalyzer()
    
    # Run analysis
    analyzer.analyze()
    
    # Print summary
    analyzer.print_summary()
    
    # Generate reports
    print("\n[?] Generate detailed report?")
    print("  1. JSON format")
    print("  2. Text format")
    print("  3. Both")
    print("  4. Skip")
    
    choice = input("\nChoice (1-4): ").strip()
    
    if choice == '1':
        analyzer.generate_report('json')
    elif choice == '2':
        analyzer.generate_report('text')
    elif choice == '3':
        analyzer.generate_report('json')
        analyzer.generate_report('text')
    
    print("\n[+] Analysis complete!")
    print("\n" + "="*60)
    print("System Analysis Tool v0.1.0 | Made by xsayfex")
    print("="*60)
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Analysis interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] Error: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")
        sys.exit(1)
