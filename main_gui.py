#!/usr/bin/env python3
"""
Full System Analysis Tool - GUI Version
=======================================
Comprehensive system analysis with modern graphical interface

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
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from tkinter.font import Font


class SystemAnalyzerGUI:
    """GUI wrapper for system analysis"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("System Analysis Tool v0.1.0 - by xsayfex")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 600)
        
        # Check admin status
        self.is_admin = self.check_admin()
        
        # Analysis results storage
        self.results = {}
        self.is_analyzing = False
        
        # Setup colors and fonts
        self.setup_theme()
        
        # Create UI
        self.create_ui()
        
    def check_admin(self) -> bool:
        """Check if running with admin privileges"""
        try:
            return windll.shell32.IsUserAnAdmin() != 0
        except:
            return False
    
    def setup_theme(self):
        """Setup color theme and fonts"""
        # Dark modern theme
        self.colors = {
            'bg_dark': '#1e1e2e',
            'bg_medium': '#2a2a3e',
            'bg_light': '#363654',
            'accent': '#7aa2f7',
            'accent_hover': '#89b4fa',
            'success': '#9ece6a',
            'warning': '#e0af68',
            'error': '#f7768e',
            'text': '#c0caf5',
            'text_dim': '#9aa5ce',
            'border': '#414868'
        }
        
        # Configure root
        self.root.configure(bg=self.colors['bg_dark'])
        
        # Fonts
        self.font_title = Font(family="Segoe UI", size=16, weight="bold")
        self.font_heading = Font(family="Segoe UI", size=12, weight="bold")
        self.font_normal = Font(family="Segoe UI", size=10)
        self.font_mono = Font(family="Consolas", size=9)
        
    def create_ui(self):
        """Create main UI components"""
        # Header
        self.create_header()
        
        # Main content area with notebook (tabs)
        self.create_notebook()
        
        # Status bar
        self.create_status_bar()
        
        # Control panel
        self.create_control_panel()
        
    def create_header(self):
        """Create header section"""
        header_frame = tk.Frame(self.root, bg=self.colors['bg_medium'], height=80)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Title
        title = tk.Label(
            header_frame,
            text="⚡ SYSTEM ANALYSIS TOOL v0.1.0",
            font=self.font_title,
            bg=self.colors['bg_medium'],
            fg=self.colors['accent']
        )
        title.pack(side='left', padx=20, pady=(15, 5))
        
        # Author credit
        author = tk.Label(
            header_frame,
            text="by xsayfex",
            font=self.font_normal,
            bg=self.colors['bg_medium'],
            fg=self.colors['text_dim']
        )
        author.pack(side='left', padx=(0, 20), pady=(20, 5))
        
        # Admin status badge
        admin_text = "🛡️ ADMIN" if self.is_admin else "⚠️ USER MODE"
        admin_color = self.colors['success'] if self.is_admin else self.colors['warning']
        
        admin_label = tk.Label(
            header_frame,
            text=admin_text,
            font=self.font_normal,
            bg=self.colors['bg_medium'],
            fg=admin_color
        )
        admin_label.pack(side='right', padx=20, pady=20)
        
        # System info
        system_text = f"{platform.system()} {platform.release()} • {platform.node()}"
        system_label = tk.Label(
            header_frame,
            text=system_text,
            font=self.font_normal,
            bg=self.colors['bg_medium'],
            fg=self.colors['text_dim']
        )
        system_label.pack(side='right', padx=20, pady=20)
        
    def create_notebook(self):
        """Create tabbed notebook interface"""
        # Container for notebook
        notebook_frame = tk.Frame(self.root, bg=self.colors['bg_dark'])
        notebook_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Style for notebook
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TNotebook', background=self.colors['bg_dark'], borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       padding=[20, 10],
                       borderwidth=0)
        style.map('TNotebook.Tab',
                 background=[('selected', self.colors['bg_light'])],
                 foreground=[('selected', self.colors['accent'])])
        
        self.notebook = ttk.Notebook(notebook_frame)
        self.notebook.pack(fill='both', expand=True)
        
        # Create tabs
        self.create_overview_tab()
        self.create_hardware_tab()
        self.create_software_tab()
        self.create_network_tab()
        self.create_security_tab()
        self.create_processes_tab()
        self.create_reports_tab()
        
    def create_overview_tab(self):
        """Create overview/dashboard tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="📊 Overview")
        
        # Create dashboard cards
        cards_frame = tk.Frame(tab, bg=self.colors['bg_dark'])
        cards_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Row 1: System, CPU
        row1 = tk.Frame(cards_frame, bg=self.colors['bg_dark'])
        row1.pack(fill='x', pady=(0, 10))
        
        self.system_card = self.create_card(row1, "💻 SYSTEM", "")
        self.cpu_card = self.create_card(row1, "⚙️ CPU", "")
        
        # Row 2: Memory, Disk
        row2 = tk.Frame(cards_frame, bg=self.colors['bg_dark'])
        row2.pack(fill='x', pady=(0, 10))
        
        self.memory_card = self.create_card(row2, "🧠 MEMORY", "")
        self.disk_card = self.create_card(row2, "💾 DISK", "")
        
        # Row 3: Network, Processes
        row3 = tk.Frame(cards_frame, bg=self.colors['bg_dark'])
        row3.pack(fill='x', pady=(0, 10))
        
        self.network_card = self.create_card(row3, "🌐 NETWORK", "")
        self.processes_card = self.create_card(row3, "📱 PROCESSES", "")
        
    def create_card(self, parent, title, content):
        """Create a dashboard card"""
        card = tk.Frame(parent, bg=self.colors['bg_medium'], relief='flat', bd=0)
        card.pack(side='left', fill='both', expand=True, padx=5)
        
        # Border effect
        border = tk.Frame(card, bg=self.colors['border'], height=2)
        border.pack(fill='x')
        
        # Title
        title_label = tk.Label(
            card,
            text=title,
            font=self.font_heading,
            bg=self.colors['bg_medium'],
            fg=self.colors['accent'],
            anchor='w'
        )
        title_label.pack(fill='x', padx=15, pady=(15, 10))
        
        # Content
        content_label = tk.Label(
            card,
            text=content,
            font=self.font_normal,
            bg=self.colors['bg_medium'],
            fg=self.colors['text'],
            justify='left',
            anchor='nw'
        )
        content_label.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        return content_label
        
    def create_hardware_tab(self):
        """Create hardware information tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="🖥️ Hardware")
        
        self.hardware_text = self.create_scrolled_text(tab)
        
    def create_software_tab(self):
        """Create software information tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="📦 Software")
        
        self.software_text = self.create_scrolled_text(tab)
        
    def create_network_tab(self):
        """Create network information tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="🌐 Network")
        
        self.network_text = self.create_scrolled_text(tab)
        
    def create_security_tab(self):
        """Create security information tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="🔒 Security")
        
        self.security_text = self.create_scrolled_text(tab)
        
    def create_processes_tab(self):
        """Create processes tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="⚡ Processes")
        
        self.processes_text = self.create_scrolled_text(tab)
        
    def create_reports_tab(self):
        """Create reports tab"""
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="📄 Reports")
        
        # Report options
        options_frame = tk.Frame(tab, bg=self.colors['bg_medium'])
        options_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(
            options_frame,
            text="📁 Export Options",
            font=self.font_heading,
            bg=self.colors['bg_medium'],
            fg=self.colors['accent']
        ).pack(anchor='w', padx=15, pady=(15, 10))
        
        # Export buttons
        buttons_frame = tk.Frame(options_frame, bg=self.colors['bg_medium'])
        buttons_frame.pack(fill='x', padx=15, pady=(0, 15))
        
        self.create_button(buttons_frame, "💾 Save as JSON", self.export_json).pack(side='left', padx=(0, 10))
        self.create_button(buttons_frame, "📝 Save as TXT", self.export_txt).pack(side='left', padx=(0, 10))
        self.create_button(buttons_frame, "📊 Save Both", self.export_both).pack(side='left')
        
        # Report preview
        self.report_text = self.create_scrolled_text(tab)
        
    def create_scrolled_text(self, parent):
        """Create a styled scrolled text widget"""
        frame = tk.Frame(parent, bg=self.colors['bg_dark'])
        frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        text = scrolledtext.ScrolledText(
            frame,
            font=self.font_mono,
            bg=self.colors['bg_medium'],
            fg=self.colors['text'],
            insertbackground=self.colors['accent'],
            selectbackground=self.colors['accent'],
            selectforeground=self.colors['bg_dark'],
            relief='flat',
            borderwidth=0,
            padx=15,
            pady=15
        )
        text.pack(fill='both', expand=True)
        
        return text
        
    def create_status_bar(self):
        """Create status bar"""
        self.status_frame = tk.Frame(self.root, bg=self.colors['bg_medium'], height=30)
        self.status_frame.pack(fill='x', side='bottom')
        self.status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            self.status_frame,
            text="Ready to analyze",
            font=self.font_normal,
            bg=self.colors['bg_medium'],
            fg=self.colors['text_dim'],
            anchor='w'
        )
        self.status_label.pack(side='left', padx=15)
        
        # Progress bar
        style = ttk.Style()
        style.configure('Custom.Horizontal.TProgressbar',
                       background=self.colors['accent'],
                       troughcolor=self.colors['bg_light'],
                       borderwidth=0)
        
        self.progress = ttk.Progressbar(
            self.status_frame,
            mode='indeterminate',
            style='Custom.Horizontal.TProgressbar',
            length=200
        )
        self.progress.pack(side='right', padx=15)
        
    def create_control_panel(self):
        """Create control panel with action buttons"""
        control_frame = tk.Frame(self.root, bg=self.colors['bg_medium'], height=70)
        control_frame.pack(fill='x', side='bottom')
        control_frame.pack_propagate(False)
        
        # Buttons container
        buttons = tk.Frame(control_frame, bg=self.colors['bg_medium'])
        buttons.pack(expand=True)
        
        # Start Analysis button
        self.analyze_btn = self.create_button(
            buttons,
            "🔍 START ANALYSIS",
            self.start_analysis,
            bg=self.colors['accent'],
            fg='white',
            width=20
        )
        self.analyze_btn.pack(side='left', padx=10)
        
        # Refresh button
        self.create_button(
            buttons,
            "🔄 Refresh",
            self.refresh_data,
            width=15
        ).pack(side='left', padx=10)
        
        # Clear button
        self.create_button(
            buttons,
            "🗑️ Clear",
            self.clear_all,
            width=15
        ).pack(side='left', padx=10)
        
    def create_button(self, parent, text, command, bg=None, fg=None, width=None):
        """Create a styled button"""
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=self.font_normal,
            bg=bg or self.colors['bg_light'],
            fg=fg or self.colors['text'],
            activebackground=self.colors['accent_hover'],
            activeforeground='white',
            relief='flat',
            cursor='hand2',
            padx=20,
            pady=10,
            width=width
        )
        
        # Hover effects
        def on_enter(e):
            btn['bg'] = self.colors['accent_hover']
            
        def on_leave(e):
            btn['bg'] = bg or self.colors['bg_light']
            
        btn.bind('<Enter>', on_enter)
        btn.bind('<Leave>', on_leave)
        
        return btn
        
    def update_status(self, message, color=None):
        """Update status bar message"""
        self.status_label.config(text=message, fg=color or self.colors['text_dim'])
        self.root.update_idletasks()
        
    def start_analysis(self):
        """Start system analysis in background thread"""
        if self.is_analyzing:
            messagebox.showwarning("Analysis Running", "Analysis is already in progress!")
            return
            
        self.is_analyzing = True
        self.analyze_btn.config(state='disabled')
        self.progress.start(10)
        self.update_status("Analyzing system...", self.colors['accent'])
        
        # Run analysis in thread
        thread = threading.Thread(target=self.run_analysis, daemon=True)
        thread.start()
        
    def run_analysis(self):
        """Perform system analysis"""
        try:
            from main import SystemAnalyzer
            
            analyzer = SystemAnalyzer()
            
            # Collect all data
            self.update_status("Gathering system information...")
            self.results['system_info'] = analyzer.get_system_info()
            
            self.update_status("Analyzing CPU...")
            self.results['cpu_info'] = analyzer.get_cpu_info()
            
            self.update_status("Analyzing memory...")
            self.results['memory_info'] = analyzer.get_memory_info()
            
            self.update_status("Analyzing disks...")
            self.results['disk_info'] = analyzer.get_disk_info()
            
            self.update_status("Analyzing network...")
            self.results['network_info'] = analyzer.get_network_info()
            
            self.update_status("Analyzing processes...")
            self.results['process_info'] = analyzer.get_process_info()
            
            self.update_status("Gathering Windows information...")
            self.results['windows_info'] = analyzer.get_windows_info()
            
            self.update_status("Scanning installed software...")
            self.results['installed_software'] = analyzer.get_installed_software()
            
            self.update_status("Checking startup programs...")
            self.results['startup_programs'] = analyzer.get_startup_programs()
            
            self.update_status("Analyzing security...")
            self.results['security_info'] = analyzer.get_security_info()
            
            self.update_status("Gathering environment variables...")
            self.results['environment_variables'] = analyzer.get_environment_variables()
            
            self.update_status("Checking battery...")
            self.results['battery_info'] = analyzer.get_battery_info()
            
            self.update_status("Getting user information...")
            self.results['users'] = analyzer.get_users()
            
            self.results['timestamp'] = datetime.datetime.now().isoformat()
            
            # Update UI
            self.root.after(0, self.display_results)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Analysis Error", f"Error during analysis:\n{str(e)}"))
            
        finally:
            self.root.after(0, self.analysis_complete)
            
    def analysis_complete(self):
        """Called when analysis completes"""
        self.is_analyzing = False
        self.analyze_btn.config(state='normal')
        self.progress.stop()
        self.update_status("Analysis complete!", self.colors['success'])
        
    def display_results(self):
        """Display analysis results in UI"""
        # Update dashboard cards
        self.update_overview()
        self.update_hardware_tab()
        self.update_software_tab()
        self.update_network_tab()
        self.update_security_tab()
        self.update_processes_tab()
        self.update_reports_tab()
        
    def update_overview(self):
        """Update overview dashboard"""
        sys_info = self.results.get('system_info', {})
        cpu_info = self.results.get('cpu_info', {})
        mem_info = self.results.get('memory_info', {})
        disk_info = self.results.get('disk_info', {})
        net_info = self.results.get('network_info', {})
        proc_info = self.results.get('process_info', {})
        
        # System card
        system_text = f"""OS: {sys_info.get('system')} {sys_info.get('release')}
Computer: {sys_info.get('node_name')}
Uptime: {sys_info.get('uptime_hours')} hours
Admin: {'Yes' if sys_info.get('is_admin') else 'No'}"""
        self.system_card.config(text=system_text)
        
        # CPU card
        cpu_text = f"""Cores: {cpu_info.get('physical_cores')}P / {cpu_info.get('total_cores')}L
Frequency: {cpu_info.get('current_frequency_mhz')} MHz
Usage: {cpu_info.get('cpu_usage_percent')}%"""
        self.cpu_card.config(text=cpu_text)
        
        # Memory card
        mem_text = f"""Total: {mem_info.get('total_gb')} GB
Used: {mem_info.get('used_gb')} GB ({mem_info.get('percentage')}%)
Available: {mem_info.get('available_gb')} GB"""
        self.memory_card.config(text=mem_text)
        
        # Disk card
        partitions = disk_info.get('partitions', [])
        if partitions:
            main_disk = partitions[0]
            disk_text = f"""Drive: {main_disk['device']}
Total: {main_disk['total_gb']} GB
Used: {main_disk['used_gb']} GB ({main_disk['percentage']}%)"""
        else:
            disk_text = "No disk information"
        self.disk_card.config(text=disk_text)
        
        # Network card
        network_text = f"""Hostname: {net_info.get('hostname')}
IP: {net_info.get('ip_address')}
Interfaces: {len(net_info.get('interfaces', []))}"""
        self.network_card.config(text=network_text)
        
        # Processes card
        proc_text = f"""Total: {proc_info.get('total_processes')}
Top Consumer:
{proc_info.get('top_memory_consumers', [{}])[0].get('name', 'N/A')}"""
        self.processes_card.config(text=proc_text)
        
    def update_hardware_tab(self):
        """Update hardware tab"""
        self.hardware_text.delete('1.0', 'end')
        
        cpu_info = self.results.get('cpu_info', {})
        mem_info = self.results.get('memory_info', {})
        disk_info = self.results.get('disk_info', {})
        battery_info = self.results.get('battery_info', {})
        
        text = "╔═══════════════════════════════════════════════════════════╗\n"
        text += "║           HARDWARE INFORMATION - v0.1.0                    ║\n"
        text += "║                  Made by xsayfex                          ║\n"
        text += "╚═══════════════════════════════════════════════════════════╝\n\n"
        
        text += "┌─ CPU ────────────────────────────────────────────────────┐\n"
        text += f"│ Physical Cores: {cpu_info.get('physical_cores')}\n"
        text += f"│ Logical Cores: {cpu_info.get('total_cores')}\n"
        text += f"│ Max Frequency: {cpu_info.get('max_frequency_mhz')} MHz\n"
        text += f"│ Current Frequency: {cpu_info.get('current_frequency_mhz')} MHz\n"
        text += f"│ Total Usage: {cpu_info.get('cpu_usage_percent')}%\n"
        text += f"│ Per-Core Usage: {cpu_info.get('per_core_usage')}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += "┌─ MEMORY ─────────────────────────────────────────────────┐\n"
        text += f"│ Total: {mem_info.get('total_gb')} GB\n"
        text += f"│ Available: {mem_info.get('available_gb')} GB\n"
        text += f"│ Used: {mem_info.get('used_gb')} GB\n"
        text += f"│ Usage: {mem_info.get('percentage')}%\n"
        text += f"│ Swap Total: {mem_info.get('swap_total_gb')} GB\n"
        text += f"│ Swap Used: {mem_info.get('swap_used_gb')} GB\n"
        text += f"│ Swap Usage: {mem_info.get('swap_percentage')}%\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += "┌─ DISK DRIVES ────────────────────────────────────────────┐\n"
        for partition in disk_info.get('partitions', []):
            text += f"│\n│ Device: {partition['device']}\n"
            text += f"│ Mount Point: {partition['mountpoint']}\n"
            text += f"│ Filesystem: {partition['filesystem']}\n"
            text += f"│ Total: {partition['total_gb']} GB\n"
            text += f"│ Used: {partition['used_gb']} GB\n"
            text += f"│ Free: {partition['free_gb']} GB\n"
            text += f"│ Usage: {partition['percentage']}%\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        if battery_info.get('available'):
            text += "┌─ BATTERY ────────────────────────────────────────────────┐\n"
            text += f"│ Percentage: {battery_info.get('percent')}%\n"
            text += f"│ Plugged In: {battery_info.get('plugged_in')}\n"
            text += f"│ Time Left: {battery_info.get('time_left_minutes')} minutes\n"
            text += "└──────────────────────────────────────────────────────────┘\n"
        
        self.hardware_text.insert('1.0', text)
        
    def update_software_tab(self):
        """Update software tab"""
        self.software_text.delete('1.0', 'end')
        
        win_info = self.results.get('windows_info', {})
        installed = self.results.get('installed_software', [])
        startup = self.results.get('startup_programs', [])
        
        text = "╔═══════════════════════════════════════════════════════════╗\n"
        text += "║           SOFTWARE INFORMATION - v0.1.0                    ║\n"
        text += "║                  Made by xsayfex                          ║\n"
        text += "╚═══════════════════════════════════════════════════════════╝\n\n"
        
        text += "┌─ WINDOWS ────────────────────────────────────────────────┐\n"
        reg_info = win_info.get('registry_info', {})
        text += f"│ Product: {reg_info.get('product_name', 'N/A')}\n"
        text += f"│ Build: {reg_info.get('current_build', 'N/A')}\n"
        text += f"│ Version: {reg_info.get('display_version', 'N/A')}\n"
        text += f"│ Release ID: {reg_info.get('release_id', 'N/A')}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += f"┌─ INSTALLED SOFTWARE ({len(installed)} applications) ───────────┐\n"
        for sw in installed[:30]:  # Top 30
            text += f"│ {sw['name'][:50]:50s} │ {sw['version'][:10]:10s} │\n"
        if len(installed) > 30:
            text += f"│ ... and {len(installed) - 30} more\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += f"┌─ STARTUP PROGRAMS ({len(startup)}) ──────────────────────────┐\n"
        for prog in startup:
            text += f"│ {prog[:60]}\n"
        text += "└──────────────────────────────────────────────────────────┘\n"
        
        self.software_text.insert('1.0', text)
        
    def update_network_tab(self):
        """Update network tab"""
        self.network_text.delete('1.0', 'end')
        
        net_info = self.results.get('network_info', {})
        
        text = "╔═══════════════════════════════════════════════════════════╗\n"
        text += "║            NETWORK INFORMATION - v0.1.0                    ║\n"
        text += "║                  Made by xsayfex                          ║\n"
        text += "╚═══════════════════════════════════════════════════════════╝\n\n"
        
        text += "┌─ GENERAL ────────────────────────────────────────────────┐\n"
        text += f"│ Hostname: {net_info.get('hostname')}\n"
        text += f"│ IP Address: {net_info.get('ip_address')}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += "┌─ INTERFACES ─────────────────────────────────────────────┐\n"
        for interface in net_info.get('interfaces', []):
            text += f"│\n│ Interface: {interface['name']}\n"
            for addr in interface['addresses']:
                text += f"│   Address: {addr['address']}\n"
                if addr.get('netmask'):
                    text += f"│   Netmask: {addr['netmask']}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        io_stats = net_info.get('io_stats', {})
        text += "┌─ I/O STATISTICS ─────────────────────────────────────────┐\n"
        text += f"│ Bytes Sent: {io_stats.get('bytes_sent_gb')} GB\n"
        text += f"│ Bytes Received: {io_stats.get('bytes_recv_gb')} GB\n"
        text += f"│ Packets Sent: {io_stats.get('packets_sent')}\n"
        text += f"│ Packets Received: {io_stats.get('packets_recv')}\n"
        text += f"│ Errors In: {io_stats.get('errors_in')}\n"
        text += f"│ Errors Out: {io_stats.get('errors_out')}\n"
        text += "└──────────────────────────────────────────────────────────┘\n"
        
        self.network_text.insert('1.0', text)
        
    def update_security_tab(self):
        """Update security tab"""
        self.security_text.delete('1.0', 'end')
        
        sec_info = self.results.get('security_info', {})
        
        text = "╔═══════════════════════════════════════════════════════════╗\n"
        text += "║            SECURITY INFORMATION - v0.1.0                   ║\n"
        text += "║                  Made by xsayfex                          ║\n"
        text += "╚═══════════════════════════════════════════════════════════╝\n\n"
        
        text += "┌─ UAC ────────────────────────────────────────────────────┐\n"
        text += f"│ Status: {'Enabled' if sec_info.get('uac_enabled') else 'Disabled'}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += "┌─ FIREWALL ───────────────────────────────────────────────┐\n"
        text += f"│ {sec_info.get('firewall_status', 'N/A')}\n"
        text += "└──────────────────────────────────────────────────────────┘\n\n"
        
        text += "┌─ WINDOWS DEFENDER ───────────────────────────────────────┐\n"
        defender = sec_info.get('windows_defender_status', 'N/A')
        text += f"│ {defender[:2000]}\n"
        text += "└──────────────────────────────────────────────────────────┘\n"
        
        self.security_text.insert('1.0', text)
        
    def update_processes_tab(self):
        """Update processes tab"""
        self.processes_text.delete('1.0', 'end')
        
        proc_info = self.results.get('process_info', {})
        
        text = "╔═══════════════════════════════════════════════════════════╗\n"
        text += "║            PROCESS INFORMATION - v0.1.0                    ║\n"
        text += "║                  Made by xsayfex                          ║\n"
        text += "╚═══════════════════════════════════════════════════════════╝\n\n"
        
        text += f"Total Processes: {proc_info.get('total_processes')}\n\n"
        
        text += "┌─ TOP MEMORY CONSUMERS ───────────────────────────────────┐\n"
        text += f"│ {'PID':>8} │ {'NAME':30} │ {'CPU%':>6} │ {'MEM%':>6} │\n"
        text += "├──────────┼────────────────────────────────┼────────┼────────┤\n"
        for proc in proc_info.get('top_memory_consumers', []):
            text += f"│ {proc['pid']:>8} │ {proc['name'][:30]:30} │ {proc['cpu_percent']:>6.1f} │ {proc['memory_percent']:>6.2f} │\n"
        text += "└──────────┴────────────────────────────────┴────────┴────────┘\n\n"
        
        text += "┌─ TOP CPU CONSUMERS ──────────────────────────────────────┐\n"
        text += f"│ {'PID':>8} │ {'NAME':30} │ {'CPU%':>6} │ {'MEM%':>6} │\n"
        text += "├──────────┼────────────────────────────────┼────────┼────────┤\n"
        for proc in proc_info.get('top_cpu_consumers', []):
            if proc['cpu_percent'] > 0:  # Only show active processes
                text += f"│ {proc['pid']:>8} │ {proc['name'][:30]:30} │ {proc['cpu_percent']:>6.1f} │ {proc['memory_percent']:>6.2f} │\n"
        text += "└──────────┴────────────────────────────────┴────────┴────────┘\n"
        
        self.processes_text.insert('1.0', text)
        
    def update_reports_tab(self):
        """Update reports tab"""
        self.report_text.delete('1.0', 'end')
        
        text = json.dumps(self.results, indent=2, ensure_ascii=False)
        self.report_text.insert('1.0', text)
        
    def export_json(self):
        """Export results as JSON"""
        if not self.results:
            messagebox.showwarning("No Data", "Please run analysis first!")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"system_analysis_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        if filename:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False)
            messagebox.showinfo("Success", f"Report saved to:\n{filename}")
            
    def export_txt(self):
        """Export results as text"""
        if not self.results:
            messagebox.showwarning("No Data", "Please run analysis first!")
            return

        try:
            reports_path = "reports"
            os.makedirs(reports_path, exist_ok=True)

            file_path = os.path.join(reports_path, "report.txt")
            print(file_path)

            content = self.report_text.get("1.0", "end-1c")

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)

            messagebox.showinfo("Success", f"Report saved to:\n{file_path}")

        except Exception as e:
            messagebox.showwarning("Error", "Failed to save report:\n" + str(e))
            
    def export_both(self):
        """Export both formats"""
        self.export_json()
        self.export_txt()
        
    def refresh_data(self):
        """Refresh analysis"""
        if not self.is_analyzing:
            self.start_analysis()
            
    def clear_all(self):
        """Clear all results"""
        if messagebox.askyesno("Clear Data", "Clear all analysis results?"):
            self.results = {}
            
            for text_widget in [self.hardware_text, self.software_text, 
                              self.network_text, self.security_text,
                              self.processes_text, self.report_text]:
                text_widget.delete('1.0', 'end')
                
            # Clear dashboard cards
            for card in [self.system_card, self.cpu_card, self.memory_card,
                        self.disk_card, self.network_card, self.processes_card]:
                card.config(text="")
                
            self.update_status("Data cleared. Ready to analyze.", self.colors['text_dim'])


def main():
    """Main entry point for GUI"""
    root = tk.Tk()
    app = SystemAnalyzerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
