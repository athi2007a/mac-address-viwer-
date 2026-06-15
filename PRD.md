# Product Requirements Document (PRD)

## Project Title

MAC Address Viewer

## Version

1.0

## Overview

The MAC Address Viewer is a Python-based desktop application that allows users to view the MAC (Media Access Control) addresses of network adapters available on their system. The application provides network interface details in a simple and user-friendly interface.

## Problem Statement

Many users and network administrators need a quick way to identify the MAC addresses of network devices for troubleshooting, device registration, network management, and security purposes. Existing methods often require command-line knowledge.

## Objective

Develop a Python application that displays MAC addresses of all available network interfaces in a graphical user interface (GUI).

## Target Users

* Students learning networking concepts
* System Administrators
* Network Engineers
* IT Support Professionals

## Functional Requirements

### FR-1: Display Network Interfaces

* The system shall detect all active and inactive network interfaces.
* The interface names shall be displayed in a list.

### FR-2: Display MAC Address

* The system shall show the MAC address associated with each selected interface.

### FR-3: Refresh Data

* Users shall be able to refresh the interface list and MAC address information.

### FR-4: Copy MAC Address

* Users shall be able to copy the displayed MAC address to the clipboard.

### FR-5: User Interface

* The application shall provide a simple GUI using Tkinter.

## Non-Functional Requirements

### NFR-1: Performance

* MAC address retrieval should complete within 2 seconds.

### NFR-2: Usability

* Interface should be intuitive and beginner-friendly.

### NFR-3: Compatibility

* Support Windows, Linux, and macOS.

### NFR-4: Reliability

* Application should handle missing network interfaces gracefully.

## System Architecture

User
↓
GUI (Tkinter)
↓
Network Interface Module
↓
psutil Library
↓
Operating System Network APIs

## Technology Stack

* Python 3.10+
* Tkinter (GUI)
* psutil (Network Information)
* pyperclip (Clipboard Support)

## User Flow

1. Launch Application
2. Detect Network Interfaces
3. Display Interface List
4. User Selects Interface
5. Display MAC Address
6. User Copies MAC Address (Optional)

## Success Criteria

* Displays all available network interfaces.
* Shows correct MAC addresses.
* Refresh functionality works correctly.
* Copy-to-clipboard feature functions properly.

## Future Enhancements

* Export MAC addresses to CSV.
* Display IP addresses alongside MAC addresses.
* Network adapter status monitoring.
* Vendor lookup based on MAC address.
