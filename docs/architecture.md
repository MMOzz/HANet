# HANet Architecture

## Overview

HANet is a distributed home automation network where a **Raspberry Pi acts as the master** and **Arduino boards serve as nodes**. The Pi master is the central controller, managing all communication, providing an API for the home network, and hosting a web server to display real-time and historical data collected from the nodes.

Communication between the master and nodes is done over **RS485**, providing a reliable, multi-drop serial bus suitable for multiple Arduino nodes.

This document describes the **high-level architecture**, device roles, and the planned communication flow.

---

## 1. Raspberry Pi Master

### Responsibilities

* Central controller for the HANet network
* Connects to the home network via Ethernet or Wi-Fi
* Hosts a web server for dashboards and data visualization
* Provides a REST API to external applications
* Manages RS485 communication with all Arduino nodes
* Stores node status and historical logs

### Components

* **API Module**: Exposes REST endpoints for accessing node data
* **Web Server**: Serves a web-based dashboard for monitoring
* **RS485 Module**: Handles sending commands and receiving data from nodes
* **Core Logic**: Processes incoming messages, updates node states, and triggers automation

---

## 2. Arduino Nodes

### Responsibilities

* Connect to the RS485 bus
* Provide sensor readings or actuator controls
* Respond to requests from the Pi master
* Remain “dumb” devices with minimal local logic

### Structure

* Each Arduino node has its own sketch (`sketch.ino`) in the repository, depending on functions it offers
* Libraries and helper functions shared across nodes are stored in `src/nodes/libraries`

---

## 3. Communication

### Protocol

* Physical layer: RS485 bus
* Message format:

  * Node ID
  * Command or message type
  * Payload (sensor value or control information)
  * Checksum for integrity
* Master polls nodes or nodes respond to requests

### Timing & Reliability

* Configurable baud rate
* Retransmission and error handling to ensure reliable communication
* Support for multiple nodes on the same RS485 bus

---

## 4. API & Web Server

### Purpose

* Provide access to real-time data from Arduino nodes
* Serve dashboards or external applications
* Optional logging and historical data visualization

### Planned Modules

* **API**: RESTful endpoints for node data and control
* **Web UI**: Dashboard for monitoring sensors, logs, and node status

---

## 5. System Diagram

```
   +---------------------+
   | Raspberry Pi Master |
   |  - API              |
   |  - Web Server       |
   |  - RS485 Manager    |
   +---------+-----------+
             |
        RS485 Bus
             |
  +----------+----------+
  |          |          |
[Arduino1] [Arduino2] [Arduino3]
  |          |          |
Sens/Act   Sensors   Actuators
```

---

## 6. Future Enhancements

* Node-to-node communication for advanced automation
* Edge computation on Arduino nodes if needed
* Integration of additional hardware (ESP32, other sensors)
* Enhanced API features and logging

---

## Notes

* All components are planned; HANet is in early development stage
* Schemas, protocols, and examples will evolve as nodes and master are implemented
* Documentation should be updated alongside implementation
