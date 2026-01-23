# HANet Protocols

## Overview

HANet uses **RS485** as the primary communication bus between the Raspberry Pi master and Arduino nodes. This document defines the message formats, communication flow, and basic error handling to ensure reliable operation.

All protocol definitions are designed to be simple, flexible, and versioned for future growth.

---

## 1. RS485 Message Structure

Each message sent over RS485 follows this structure:

| Field      | Size        | Description                          |
| ---------- | ----------- | ------------------------------------ |
| Start Byte | 1 byte      | Constant value, e.g., 0xAA           |
| Node ID    | 1 byte      | Target node or source node ID        |
| Command    | 1 byte      | Type of command or message           |
| Length     | 1 byte      | Number of payload bytes              |
| Payload    | 0-255 bytes | Data (sensor values, control values) |
| Checksum   | 1 byte      | XOR of all previous bytes            |
| End Byte   | 1 byte      | Constant value, e.g., 0x55           |

### Example Packet

```
[0xAA][0x01][0x10][0x02][0x05][0x0A][0x??][0x55]
```

* 0xAA ? Start
* 0x01 ? Node ID 1
* 0x10 ? Command type (e.g., SENSOR_READ)
* 0x02 ? Payload length 2 bytes
* 0x05 0x0A ? Payload (sensor data)
* 0x?? ? Checksum
* 0x55 ? End

---

## 2. Command Types

| Command      | Code (Hex) | Description            |
| ------------ | ---------- | ---------------------- |
| PING         | 0x01       | Test node connectivity |
| SENSOR_READ  | 0x10       | Request sensor values  |
| SENSOR_WRITE | 0x11       | Send sensor data       |
| ACTUATOR_ON  | 0x20       | Turn on an actuator    |
| ACTUATOR_OFF | 0x21       | Turn off an actuator   |
| STATUS_REQ   | 0x30       | Request node status    |
| STATUS_RESP  | 0x31       | Node status response   |

> Additional commands can be defined as the project grows.

---

## 3. Node IDs

* Each Arduino node has a **unique ID** (1–255)
* Master uses ID `0x00` for broadcast commands
* Node ID `0xFF` reserved for system messages

---

## 4. Error Handling

* **Checksum validation**: discard invalid packets
* **Retries**: master retries failed requests up to N times
* **Timeouts**: nodes expected to respond within X ms
* **Logging**: errors logged on master for troubleshooting

---

## 5. Communication Flow

1. Master polls nodes sequentially
2. Node responds with payload
3. Master validates checksum and updates state
4. If node does not respond, master logs error and retries
5. Master exposes data via API / webserver

```
[Pi Master] --poll--> [Node1]
[Node1] --response--> [Pi Master] --update--> [Web Server/API]
```

> For future: support event-driven messages from nodes if needed.

---

## 6. Versioning

* Protocol version included in payload header for backward compatibility
* Initial version: `v0.1`
* All changes to commands or message formats documented in `schemas/messages.json`

---

## 7. Notes

* RS485 bus supports multiple Arduino nodes
* Only the master initiates polling for now
* Nodes are mostly “dumb”, all automation logic resides on the Pi master
* Message formats and commands may evolve as more sensors/actuators are added
