# MAC Address Viewer

A Python desktop application that displays the MAC addresses of all network interfaces on your system through a clean and simple GUI.

---

## Features

- Lists all available network interfaces (active and inactive)
- Displays the MAC address and status of a selected interface
- Copy MAC address to clipboard with one click
- Refresh button to reload live network data
- Works on Windows, Linux, and macOS

---

## Requirements

- Python 3.10 or higher
- [psutil](https://github.com/giampaolo/psutil)
- tkinter (included with Python by default)

---

## Installation

**1. Clone or download the project**

```bash
git clone https://github.com/your-username/mac-address-viewer.git
cd mac-address-viewer
```

Or simply download and extract the ZIP.

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Usage

```bash
python mac_address_viewer.py
```

**How to use the app:**

1. Launch the application — all network interfaces load automatically.
2. Click an interface name from the left panel.
3. The MAC address and status (Active/Inactive) appear on the right.
4. Click **Copy MAC** to copy the address to your clipboard.
5. Click **Refresh** to reload the latest network information.
6. Click **Exit** to close the application.

---

## Project Structure

```
mac address viewer/
├── mac_address_viewer.py   # Main application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── PRD.md                  # Product Requirements Document
```

---

## Technology Stack

| Component  | Technology          |
|------------|---------------------|
| Language   | Python 3.10+        |
| GUI        | Tkinter             |
| Networking | psutil              |
| Clipboard  | Tkinter (built-in)  |

---

## Future Enhancements

- Export MAC addresses to CSV
- Display IP addresses alongside MAC addresses
- Network adapter status monitoring
- Vendor lookup based on MAC address (OUI database)
- Dark mode support

---

## License

This project is open source and available under the [MIT License](LICENSE).
