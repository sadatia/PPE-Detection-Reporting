# PTJV MPDP-PK1 | AI-CCTV Safety Analytics & Compliance Dashboard

**AI-Powered Construction Safety Monitoring, PPE Compliance Detection & Intelligent Incident Alerting**

An AI-powered CCTV safety monitoring platform developed for internal use at Matarbari Construction Site.

The platform integrates real-time video analytics, automated PPE compliance detection, AI-assisted false-alarm verification, incident auditing, and multi-channel safety alerts into a centralized web dashboard.

Designed for continuous construction-site monitoring, the system combines **YOLO computer vision**, **Gemma 4 via Ollama**, **Flask**, **Synology NAS recording**, and **Barix public-address integration** to support proactive safety management.

---

## 1. System Overview

| Component | Technology / Configuration |
|---|---|
| Project | Matarbari Construction Site  |
| Organization | XXXXXX |
| Location | Dhalghata, Bangladesh |
| Operating System | Ubuntu Desktop |
| GPU | NVIDIA GeForce GTX 1080 Ti (Pascal) |
| Camera Infrastructure | 6 RTSP IP Cameras |
| Camera IDs | `CAM_01` to `CAM_06` |
| Object Detection | YOLOv8s FP16 |
| PPE Detection Model | `matarbari_ppe_v1.pt` |
| AI Verification | Gemma 4 (`gemma4:e2b`) |
| AI Runtime | Ollama with GPU acceleration |
| Backend | Python / Flask |
| Dashboard Port | `5050` |
| Video Recording | Direct RTSP stream copy |
| Recording Storage | Synology NAS |
| Alert Channels | Telegram, WhatsApp, Barix PA |
| Service Management | systemd |
| Access Control | Role-Based Access Control (RBAC) |

### Core Objectives

- Improve PPE compliance monitoring across construction areas.
- Automatically identify workers without required safety equipment.
- Reduce false alarms through secondary AI verification.
- Provide real-time safety visibility to authorized personnel.
- Maintain incident records for auditing and compliance reporting.
- Deliver automated notifications through multiple communication channels.
- Centralize camera, GPU, AI model, and system-health monitoring.

---

## 2. System Architecture

flowchart TB
    subgraph INPUT["1. Camera Streams (6x RTSP)"]
        CAM["CAM_01 – CAM_06<br/>(Dahua / Hikvision Substreams)"]
    end

    subgraph SERVICES["2. Core Backend Services (Ubuntu + GTX 1080 Ti)"]
        REC["cctv-recorder.service<br/>Direct Stream Copy"]
        ANA["cctv-analytics.service<br/>OpenCV + YOLO + Tracker"]
        OLL["Ollama Server<br/>gemma4:e2b (100% GPU)"]
        WEB["cctv-dashboard.service<br/>Flask Web App (:5050)"]
    end

    subgraph STORAGE["3. Storage & Config"]
        NAS[("Synology NAS<br/>Video Archive & Snapshots")]
        DB[("Audit Database<br/>Violations & Status")]
        CFG["config/branding.json<br/>& rules.yaml / cameras.yaml"]
    end

    subgraph PIPELINE["4. PPE Detection & Verification Logic"]
        DET["Person + PPE Detection<br/>(matarbari_ppe_v1.pt / YOLOv8s)"]
        HSV["HSV Color Fallback<br/>(Top 20%, Center 60%, ≥22% fill)"]
        CHK{"Compliant?"}
        GRN["Draw GREEN Box<br/>COMPLIANT"]
        RED["Draw RED Box<br/>MISSING: HELMET / VEST"]
        PER{"Persists ≥ 5.0s?"}
        VER{"Gemma 4 Verification<br/>is_real == True?"}
        SUP["Suppress False Alarm"]
    end

    subgraph OUTPUT["5. Alerts & User Interface"]
        WA["WhatsApp Photo Alert"]
        TG["Telegram Photo Alert"]
        PA["Barix PA Announcer<br/>(.13 / .16)"]
        UI["Web Dashboard UI<br/>• Live 6-Camera Matrix<br/>• Audit Logs & Triage<br/>• Gemma 4 Status Pill<br/>• System Settings (Branding)"]
    end

    CAM --> REC --> NAS
    CAM --> ANA --> DET
    DET --> HSV --> CHK
    CHK -- Yes --> GRN --> UI
    CHK -- No --> RED --> PER
    PER -- No --> ANA
    PER -- Yes --> OLL --> VER
    VER -- False Alarm --> SUP --> DB
    VER -- Real Violation --> NAS
    VER -- Real Violation --> DB
    VER -- Real Violation --> WA
    VER -- Real Violation --> TG
    VER -- Real Violation --> PA

    CFG --> WEB
    CFG --> ANA
    OLL -. "/api/gemma-status (10s poll)" .-> WEB
    DB --> WEB --> UI


The platform operates through three primary services:

| Service | Function |
|---|---|
| `cctv-analytics.service` | RTSP processing, YOLO detection, PPE tracking, AI verification, and alert triggering |
| `cctv-dashboard.service` | Flask web dashboard, API endpoints, user management, and incident auditing |
| `cctv-recorder.service` | Continuous camera recording to Synology NAS |

### Detection and Alerting Workflow

1. Six RTSP cameras provide live video streams.
2. The recording service archives video directly to Synology NAS.
3. The analytics service processes video frames using YOLO.
4. Detected workers are evaluated for helmet and vest compliance.
5. Compliant workers receive green bounding boxes.
6. Potential PPE violations receive red bounding boxes.
7. Violations must persist for at least five seconds.
8. Persistent violations are submitted to Gemma 4 for verification.
9. False alarms are suppressed and logged.
10. Confirmed violations are recorded and distributed through configured alert channels.

### AI Detection Pipeline

**RTSP Cameras → YOLO Person Detection → PPE Classification → Persistence Tracking → Gemma 4 Verification → Incident Logging → Automated Alerts**

The system separates real-time object detection from secondary AI verification to reduce unnecessary notifications while maintaining continuous camera monitoring.

---

## 3. PPE Detection and Compliance Classification

The detection engine identifies workers and evaluates their required personal protective equipment.
<img width="2720" height="1530" alt="image" src="https://github.com/user-attachments/assets/322f8562-8207-4a33-bdc0-bf0197380faa" />

### Detection Categories

| Visual Indicator | Detection Label | Description | System Action |
|---|---|---|---|
| 🟩 Green | `COMPLIANT` | Worker has the required helmet and high-visibility vest or approved uniform | Display only |
| 🟥 Red | `MISSING: helmet` | Helmet not detected | Start violation timer |
| 🟥 Red | `MISSING: vest` | Safety vest or approved uniform not detected | Start violation timer |
| 🟥 Red | `MISSING PPE: HELMET, VEST` | Both required PPE items are missing | Start violation timer |

### Violation Persistence

To prevent unnecessary alarms caused by brief occlusions, camera movement, or temporary detection uncertainty, potential violations are monitored over time.

**Configured persistence threshold: 5.0 seconds**

A violation becomes eligible for AI verification only after the configured persistence condition is satisfied.

---

## 4. YOLO Detection and HSV Fallback Optimization

The primary PPE detection model is:

`matarbari_ppe_v1.pt`

The system also supports YOLOv8s FP16 processing and HSV-based fallback checks.

### Helmet Detection Improvements

The helmet verification logic has been refined to reduce incorrect compliance classifications caused by environmental objects.

Examples include:

- Blue construction gates
- Guard booths
- White walls
- Bright skies
- Background structures resembling safety helmets

### HSV Verification Parameters

Configuration file:

`core/inference/tracker.py`

| Parameter | Configuration |
|---|---|
| Head Region | Top 20% of person bounding box |
| Horizontal Crop | Center 60% |
| White Detection | `V >= 200`, `S <= 35` |
| Blue Detection | `S >= 130` |
| Previous Fill Threshold | 5% |
| Intermediate Threshold | 14% |
| Current Fill Threshold | 22% |

The tightened thresholds are intended to reduce false-compliant classifications from background colors.

### Detection Strategy

The system combines:

1. YOLO-based person and PPE detection.
2. Region-specific helmet analysis.
3. HSV color-based fallback verification.
4. Temporal persistence tracking.
5. Gemma 4 secondary AI verification.

This layered approach helps improve the reliability of automated safety monitoring.

---

## 5. Gemma 4 AI False-Alarm Verification

The system uses **Gemma 4 through Ollama** as a secondary verification layer.

### Model Configuration

| Component | Configuration |
|---|---|
| AI Engine | Ollama |
| Model | `gemma4:e2b` |
| Processing | GPU accelerated |
| Target GPU Mode | 100% GPU |
| Approximate Verification Time | 1.5 seconds |
| Ollama API | `http://localhost:11434` |
| Verification Trigger | Persistent PPE violation |

### Verification Process

When a PPE violation persists for at least five seconds:

1. The analytics engine prepares the relevant detection image.
2. The image is submitted to the Gemma 4 verification process.
3. The AI model evaluates the suspected PPE violation.
4. The verification result determines whether the alert proceeds.

### Verification Outcomes

**Confirmed Violation**

When `is_real == true`:

- Save incident snapshot.
- Record the incident in the audit database.
- Trigger configured notifications.
- Update the dashboard incident history.
- Initiate Barix PA announcements when applicable.

**False Alarm**

When `is_real == false`:

- Suppress external alerts.
- Record the false-positive verification result.
- Continue monitoring the camera.

This secondary verification layer is designed to minimize unnecessary alerts without interrupting the primary detection pipeline.

---

## 6. Real-Time Gemma 4 Monitoring

The dashboard includes a dedicated **Gemma 4 GPU Status Indicator**.

API endpoint:

`GET /api/gemma-status`

The endpoint queries the local Ollama runtime:

`http://localhost:11434/api/ps`

### Status Indicators

| Status | Color | Meaning |
|---|---|---|
| ONLINE | 🟢 Green | Model loaded in GPU memory |
| IDLE | 🟡 Yellow | Ollama reachable, model unloaded |
| OFFLINE | 🔴 Red | Ollama unavailable or API error |

### Displayed Information

The dashboard can display:

- Model availability
- Model name
- Processor mode
- GPU allocation percentage
- VRAM usage in MB
- Current runtime status

**Refresh interval: 10 seconds**

The status indicator appears in the dashboard header alongside the Barix PA monitoring indicator.

### Verify Model Status

Run on the Ubuntu host:

`ollama ps`

---

## 7. Centralized Web Dashboard

The Flask dashboard provides a centralized interface for live monitoring, safety incident management, and system administration.

**Local URL:** `http://localhost:5050`

### Main Features

- Six-camera live monitoring matrix
- Real-time PPE detection overlays
- Camera connectivity monitoring
- AI verification status
- GPU and hardware telemetry
- Incident audit logs
- Safety violation snapshots
- Barix PA monitoring
- User management
- Role-based access control
- Organization branding
- System settings

### Live Camera Matrix

The dashboard supports a six-camera monitoring grid.

Each camera is identified using a unique camera ID:

| Camera | Identifier |
|---|---|
| Camera 1 | `CAM_01` |
| Camera 2 | `CAM_02` |
| Camera 3 | `CAM_03` |
| Camera 4 | `CAM_04` |
| Camera 5 | `CAM_05` |
| Camera 6 | `CAM_06` |

### Dashboard Screenshots

#### Live Camera Monitoring

*A potentially unsafe link has been removed*

*Six-camera monitoring grid with live AI status indicators.*

#### Incident Audit Logs

*A potentially unsafe link has been removed*

*Centralized incident tracking and administrative controls.*

#### Live PPE Detection

*A potentially unsafe link has been removed*

*PPE detection example from CAM_03 at PLA1 West Gate.*

---

## 8. Automated Safety Alerts

Confirmed PPE violations can trigger multiple alert channels.

### Telegram Notifications

The Telegram integration supports:

- Incident image delivery
- Camera identification
- PPE violation classification
- Automated safety notifications

### WhatsApp Notifications

WhatsApp alerts provide an additional communication channel for safety personnel.

Supported workflow:

- Confirmed violation detection
- Incident snapshot preparation
- Automated photo notification

### Barix Public Address Integration

The platform integrates with Barix network audio devices for automated safety announcements.

Configured Barix device addresses include:

- `.13`
- `.16`

The devices can be used to broadcast safety warnings following confirmed violations.

### Alert Processing Sequence

**Confirmed Incident → Audit Database → Snapshot → Telegram / WhatsApp / Dashboard / Barix PA**

External notifications are triggered after the AI verification stage.

---

## 9. Continuous CCTV Recording

The recording service operates independently of the PPE analytics pipeline.

Service:

`cctv-recorder.service`

### Recording Architecture

- Direct RTSP stream capture
- Stream-copy recording
- Synology NAS storage
- Independent recording service
- Continuous camera archiving

The stream-copy approach avoids unnecessary video re-encoding and helps reduce GPU and CPU overhead.

This separation allows recording and analytics to operate as independent services.

---

## 10. Organization Branding and System Settings

The dashboard supports configurable organization branding.

Configuration file:

`config/branding.json`

### Branding Options

Authorized users can configure:

- Application name
- Company name
- Project name
- Project location
- Company logo

Supported logo formats:

- PNG
- JPG
- WEBP
- SVG

### Dynamic Branding

Branding changes are reflected in:

- Dashboard header
- Browser page title
- Login page
- Organization identity elements

### Branding API

| Endpoint | Method | Description |
|---|---|---|
| `/api/branding` | GET | Retrieve branding configuration |
| `/api/branding` | POST | Update organization branding |
| `/api/branding/logo` | POST | Upload organization logo |

Uploaded logos are stored in:

`web/static/uploads/`

The application updates the branding configuration with the uploaded logo URL.

---

## 11. Role-Based Access Control

The dashboard uses authentication and role-based access controls to protect administrative functionality.

### Public Routes

The following routes are exempt from login requirements:

- `/login`
- `/logout`
- `/static/*`
- `GET /api/gemma-status`
- `GET /api/branding`

### Protected Routes

Authenticated access is required for:

- System-health monitoring
- Hardware telemetry
- Camera information
- Incident audit records
- User management
- Administrative configuration

Administrative privileges should be enforced for sensitive operations, including user management and branding changes.

---

## 12. REST API Reference

| Endpoint | Method | Authentication | Description |
|---|---|---|---|
| `/api/gemma-status` | GET | Public | Ollama model and GPU status |
| `/api/branding` | GET | Public | Organization branding profile |
| `/api/branding` | POST | Required | Update branding settings |
| `/api/branding/logo` | POST | Required | Upload organization logo |
| `/api/system_health` | GET | Required | Service and system health |
| `/api/system_telemetry` | GET | Required | CPU, GPU, RAM, and storage metrics |
| `/api/cameras` | GET | Required | Camera metadata and connectivity |
| `/api/violations` | GET | Required | PPE incident audit records |

Administrative endpoints should additionally enforce the appropriate RBAC permissions.

---

## 13. Service Management

All application services are managed through systemd.

### Check Service Status

Run:

`sudo systemctl status cctv-analytics.service cctv-dashboard.service cctv-recorder.service`

### Restart Analytics

Use after changes to the detection engine, tracker, or analytics configuration.

`sudo systemctl restart cctv-analytics.service`

### Restart Dashboard

Use after changes to the Flask application or backend API.

`sudo systemctl restart cctv-dashboard.service`

### Restart Recorder

`sudo systemctl restart cctv-recorder.service`

### Verify Ollama

`ollama ps`

### Monitor Analytics Logs

`sudo journalctl -u cctv-analytics.service -f`

### Filter AI Verification and Alert Logs

`sudo journalctl -u cctv-analytics.service -f | grep -E "ALARM|Gemma 4|Suppressed|Telegram|WhatsApp"`

---

## 14. API Health Checks

### Gemma 4 Status

`curl -s http://localhost:5050/api/gemma-status | python3 -m json.tool`

### Organization Branding

`curl -s http://localhost:5050/api/branding | python3 -m json.tool`

### System Health

`curl -s http://localhost:5050/api/system_health | python3 -m json.tool`

**Note:** Protected endpoints require an authenticated session.

---

## 15. Operational Notes

### Camera Availability

Current operational observations:

- `CAM_01`: Temporarily offline due to a local power issue.
- `CAM_04`: Temporarily offline due to a local power issue.

The analytics daemon automatically retries camera connections.

Normal monitoring is expected to resume after power restoration and successful RTSP reconnection.

### GPU Resource Management

The GTX 1080 Ti supports the system's GPU-accelerated analytics workload.

GPU utilization should be monitored because the host runs both:

- YOLO-based video analytics
- Gemma 4 verification through Ollama

Concurrent workloads may affect inference latency and available GPU memory.

### Backup Files

Local backup files matching `.bak_*` are excluded from Git through `.gitignore`.

### Security Considerations

For production deployment:

- Restrict access to the Flask dashboard.
- Protect RTSP camera credentials.
- Store messaging API credentials securely.
- Restrict administrative endpoints.
- Limit Ollama API exposure to trusted interfaces.
- Maintain access controls for incident snapshots.
- Protect Synology NAS recording shares.
- Apply appropriate retention and access policies to incident records.

---

## 16. Project Directory Reference

Key project paths and files:

| Path | Purpose |
|---|---|
| `/home/zeus/ai-cctv/` | Project root |
| `core/inference/tracker.py` | PPE tracking and HSV verification |
| `web/app.py` | Flask dashboard and API |
| `config/branding.json` | Organization branding |
| `web/static/uploads/` | Uploaded branding assets |
| `docs/images/` | Documentation screenshots |
| `README.md` | Project documentation |
| `.gitignore` | Git exclusion rules |

---

## 17. Changelog

### 2026-12-18

**Gemma 4 Monitoring**

- Added `/api/gemma-status`.
- Integrated Ollama model-state monitoring.
- Added a live Gemma 4 dashboard status indicator.
- Added processor and GPU memory information.
- Configured automatic status refresh every 10 seconds.

**Organization Branding**

- Added `config/branding.json`.
- Implemented `/api/branding`.
- Implemented `/api/branding/logo`.
- Added System Settings to the dashboard sidebar.
- Enabled dynamic branding on the dashboard and login page.

**Authentication and Access**

- Exempted public branding retrieval from authentication.
- Exempted Gemma 4 status retrieval from authentication.

**PPE Detection Improvements**

- Tightened HSV helmet detection thresholds.
- Refined the head-region crop.
- Increased helmet fallback fill threshold to 22%.
- Improved protection against background-related false compliance.

**Dashboard Improvements**

- Removed the duplicate `GEMMA 4: CHECKING...` indicator.
- Consolidated AI monitoring information in the dashboard header.

---

## 18. Future Enhancements

Potential improvements include:

- PPE compliance trend analysis
- Daily and weekly safety reports
- Camera-specific violation statistics
- Automated incident escalation
- Safety compliance dashboards
- Incident acknowledgment workflows
- AI verification performance analytics
- Centralized alert history
- Recording-to-incident playback integration
- Automated system-health notifications

---

## 19. Project Information

**Project:** Matarbari Construction Project  
**Organization:** PTJV  
**Location:** Dhalghata, Bangladesh  
**System:** AI-CCTV Safety Analytics & Compliance Dashboard  
**Platform:** Ubuntu / NVIDIA GPU / YOLO / Ollama / Flask / Synology NAS

### Purpose

To support construction-site safety through intelligent video analytics, automated PPE monitoring, incident verification, and centralized operational visibility.

**PTJV | MPDP-PK1 | AI-Powered Construction Safety Monitoring**
