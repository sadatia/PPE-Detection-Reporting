<img width="2066" height="1434" alt="gemini-mermaid" src="https://github.com/user-attachments/assets/e703a267-598e-445e-9984-233011dff3fd" /># PTJV MPDP-PK1 | AI-CCTV Safety Analytics & Compliance Dashboard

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

![Uploading <svg class="light gemini-mermaid" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2066 1434" width="2066" height="1434" role="img" aria-label="Flowchart diagram"><style>svg.gemini-mermaid{--bg:#ffffff;--node:#f2f0f0;--accent:#dcf1ff;--purple:#eeecff;--teal:#daf5f0;--lime:#ecf8d8;--crit:#d93025;--crit-bg:#fce8e6;--stroke:rgba(31,31,31,0.16);--edge:#57595d;--ink:#1f1f1f;--sub:#57595d;--life:rgba(31,31,31,0.22);--c1:#3186ff;--c2:#6a64fd;--c3:#009c88;--c4:#5e8f16;--group:rgba(31,31,31,0.03);font-family:"Google Sans Flex","Google Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;}svg.gemini-mermaid.dark{--bg:#1f1f1f;--node:#272727;--accent:#192967;--purple:#2b2759;--teal:#123833;--lime:#283814;--crit:#f28b82;--crit-bg:#4a1d1a;--stroke:rgba(255,255,255,0.16);--edge:#a6a8ad;--ink:#ececec;--sub:#a6a8ad;--life:rgba(255,255,255,0.24);--c1:#7cb6ff;--c2:#9b96ff;--c3:#3ad9c3;--c4:#b5ed5f;--group:rgba(255,255,255,0.04);}svg.gemini-mermaid text{font-family:inherit;}</style><defs><marker id="fl-arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="var(--edge)"/></marker></defs><rect x="40" y="422" width="220" height="143" rx="18" fill="var(--group)" stroke="var(--stroke)" stroke-width="1.2"/><text x="54" y="442" font-size="12" font-weight="600" fill="var(--sub)">1. Camera Streams (6x RTSP)</text><rect x="496" y="368.5" width="668" height="250" rx="18" fill="var(--group)" stroke="var(--stroke)" stroke-width="1.2"/><text x="510" y="388.5" font-size="12" font-weight="600" fill="var(--sub)">2. Core Backend Services (Ubuntu + GTX 1080 Ti)</text><rect x="1388" y="154" width="496" height="679" rx="18" fill="var(--group)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1402" y="174" font-size="12" font-weight="600" fill="var(--sub)">4. PPE Detection &amp; Verification Logic</text><rect x="28" y="1053.5" width="244" height="312" rx="18" fill="var(--group)" stroke="var(--stroke)" stroke-width="1.2"/><text x="42" y="1073.5" font-size="12" font-weight="600" fill="var(--sub)">3. Storage &amp; Config</text><rect x="706" y="1013" width="248" height="393" rx="18" fill="var(--group)" stroke="var(--stroke)" stroke-width="1.2"/><text x="720" y="1033" font-size="12" font-weight="600" fill="var(--sub)">5. Alerts &amp; User Interface</text><path d="M 1003.6 472.5 C 1003.6 506.5, 881.9 506.5, 881.9 540.5" fill="none" stroke="var(--edge)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#fl-arr)"/><path d="M 1509.4 279.5 C 1509.4 314.8, 1519.1 314.8, 1519.1 350" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1555.7 427 C 1555.7 461, 1610.9 461, 1610.9 495" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1606.3 557 C 1606.3 591, 1541.3 591, 1541.3 625" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1659.3 557 C 1659.3 591, 1710.3 591, 1710.3 625" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1710.3 683 C 1710.3 717, 1659.3 717, 1659.3 751" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1755.4 282 C 1755.4 324.3, 1758.3 324.3, 1758.3 366.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 226.5 499.5 L 312 499.5 Q 320 499.5 320 491.5 L 320 444.5 Q 320 436.5 328 436.5 L 516 436.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 516 450.5 L 344 450.5 Q 336 450.5 336 458.5 L 336 1134.5 Q 336 1142.5 328 1142.5 L 250.5 1142.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 226.5 513.5 L 344 513.5 Q 352 513.5 352 505.5 L 352 53 Q 352 45 360 45 L 800.5 45 Q 808.5 45 808.5 53 L 808.5 414.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 836.5 414.5 L 836.5 69 Q 836.5 61 844.5 61 L 1204 61 Q 1212 61 1212 69 L 1212 233 Q 1212 241 1220 241 L 1408 241" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1439.5 654 L 1236 654 Q 1228 654 1228 662 L 1228 1327.5 Q 1228 1335.5 1220 1335.5 L 934 1335.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1548.5 775 L 1252 775 Q 1244 775 1244 767 L 1244 85 Q 1244 77 1236 77 L 858.5 77 Q 850.5 77 850.5 85 L 850.5 414.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1548.5 789 L 1268 789 Q 1260 789 1260 781 L 1260 458.5 Q 1260 450.5 1252 450.5 L 1144 450.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1144 436.5 L 1268 436.5 Q 1276 436.5 1276 428.5 L 1276 101 Q 1276 93 1284 93 L 1746 93 Q 1754 93 1754 101 L 1754 200" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1848.5 388.5 L 1902 388.5 Q 1910 388.5 1910 396.5 L 1910 867 Q 1910 875 1902 875 L 376 875 Q 368 875 368 883 L 368 1221.5 Q 368 1229.5 360 1229.5 L 229 1229.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1864 227 L 1918 227 Q 1926 227 1926 235 L 1926 883 Q 1926 891 1918 891 L 392 891 Q 384 891 384 899 L 384 1120.5 Q 384 1128.5 376 1128.5 L 250.5 1128.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1864 269 L 1934 269 Q 1942 269 1942 277 L 1942 899 Q 1942 907 1934 907 L 408 907 Q 400 907 400 915 L 400 1207.5 Q 400 1215.5 392 1215.5 L 229 1215.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1864 213 L 1950 213 Q 1958 213 1958 221 L 1958 915 Q 1958 923 1950 923 L 1300 923 Q 1292 923 1292 931 L 1292 1073 Q 1292 1081 1284 1081 L 919 1081" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1864 241 L 1966 241 Q 1974 241 1974 249 L 1974 931 Q 1974 939 1966 939 L 1316 939 Q 1308 939 1308 947 L 1308 1139 Q 1308 1147 1300 1147 L 917.5 1147" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 1864 255 L 1982 255 Q 1990 255 1990 263 L 1990 947 Q 1990 955 1982 955 L 1332 955 Q 1324 955 1324 963 L 1324 1212 Q 1324 1220 1316 1220 L 912 1220" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 252 1323.5 L 408 1323.5 Q 416 1323.5 416 1315.5 L 416 584.5 Q 416 576.5 424 576.5 L 737 576.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 252 1309.5 L 424 1309.5 Q 432 1309.5 432 1301.5 L 432 117 Q 432 109 440 109 L 814.5 109 Q 822.5 109 822.5 117 L 822.5 414.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 229 1243.5 L 440 1243.5 Q 448 1243.5 448 1235.5 L 448 570.5 Q 448 562.5 456 562.5 L 737 562.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><path d="M 830 598.5 L 830 963 Q 830 971 838 971 L 1332 971 Q 1340 971 1340 979 L 1340 1313.5 Q 1340 1321.5 1332 1321.5 L 934 1321.5" fill="none" stroke="var(--edge)" stroke-width="1.6" marker-end="url(#fl-arr)"/><rect x="73.5" y="468" width="153" height="77" rx="14" fill="var(--accent)" stroke="var(--stroke)" stroke-width="1.2"/><text x="150" y="492.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">CAM_01 – CAM_06</text><text x="150" y="511.4" text-anchor="middle" font-size="12" fill="var(--sub)">(Dahua / Hikvision</text><text x="150" y="529.9" text-anchor="middle" font-size="12" fill="var(--sub)">Substreams)</text><rect x="516" y="414.5" width="176" height="58" rx="14" fill="var(--purple)" stroke="var(--stroke)" stroke-width="1.2"/><text x="604" y="439.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">cctv-recorder.service</text><text x="604" y="457.6" text-anchor="middle" font-size="12" fill="var(--sub)">Direct Stream Copy</text><rect x="736" y="414.5" width="187" height="58" rx="14" fill="var(--purple)" stroke="var(--stroke)" stroke-width="1.2"/><text x="829.5" y="439.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">cctv-analytics.service</text><text x="829.5" y="457.6" text-anchor="middle" font-size="12" fill="var(--sub)">OpenCV + YOLO + Tracker</text><rect x="967" y="414.5" width="177" height="58" rx="14" fill="var(--purple)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1055.5" y="439.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Ollama Server</text><text x="1055.5" y="457.6" text-anchor="middle" font-size="12" fill="var(--sub)">gemma4:e2b (100% GPU)</text><rect x="737" y="540.5" width="186" height="58" rx="14" fill="var(--purple)" stroke="var(--stroke)" stroke-width="1.2"/><text x="830" y="565.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">cctv-dashboard.service</text><text x="830" y="583.6" text-anchor="middle" font-size="12" fill="var(--sub)">Flask Web App (:5050)</text><rect x="1408" y="202.5" width="192" height="77" rx="14" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1504" y="227.4" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Person + PPE Detection</text><text x="1504" y="245.9" text-anchor="middle" font-size="12" fill="var(--sub)">(matarbari_ppe_v1.pt /</text><text x="1504" y="264.4" text-anchor="middle" font-size="12" fill="var(--sub)">YOLOv8s)</text><rect x="1423.5" y="350" width="202" height="77" rx="14" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1524.5" y="374.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">HSV Color Fallback</text><text x="1524.5" y="393.4" text-anchor="middle" font-size="12" fill="var(--sub)">(Top 20%, Center 60%, ≥22%</text><text x="1524.5" y="411.9" text-anchor="middle" font-size="12" fill="var(--sub)">fill)</text><polygon points="1636,495 1703,526 1636,557 1569,526" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1636" y="530.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Compliant?</text><rect x="1439.5" y="625" width="148" height="58" rx="14" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1513.5" y="649.6" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Draw GREEN Box</text><text x="1513.5" y="668.1" text-anchor="middle" font-size="12" fill="var(--sub)">COMPLIANT</text><rect x="1631.5" y="625" width="201" height="58" rx="14" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1732" y="649.6" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Draw RED Box</text><text x="1732" y="668.1" text-anchor="middle" font-size="12" fill="var(--sub)">MISSING: HELMET / VEST</text><polygon points="1636,751 1723.5,782 1636,813 1548.5,782" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1636" y="786.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Persists ≥ 5.0s?</text><polygon points="1754,200 1864,241 1754,282 1644,241" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1754" y="236.6" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Gemma 4 Verification</text><text x="1754" y="255.1" text-anchor="middle" font-size="12" fill="var(--sub)">is_real == True?</text><rect x="1669.5" y="366.5" width="179" height="44" rx="14" fill="var(--node)" stroke="var(--stroke)" stroke-width="1.2"/><text x="1759" y="393.4" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Suppress False Alarm</text><path d="M 49.5 1107.5 A 100.5 8 0 0 1 250.5 1107.5 L 250.5 1163.5 A 100.5 8 0 0 1 49.5 1163.5 Z" fill="var(--teal)" stroke="var(--stroke)" stroke-width="1.2"/><ellipse cx="150" cy="1107.5" rx="100.5" ry="8" fill="var(--teal)" stroke="var(--stroke)" stroke-width="1.2"/><text x="150" y="1131.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Synology NAS</text><text x="150" y="1149.6" text-anchor="middle" font-size="12" fill="var(--sub)">Video Archive &amp; Snapshots</text><path d="M 71 1201.5 A 79 8 0 0 1 229 1201.5 L 229 1257.5 A 79 8 0 0 1 71 1257.5 Z" fill="var(--teal)" stroke="var(--stroke)" stroke-width="1.2"/><ellipse cx="150" cy="1201.5" rx="79" ry="8" fill="var(--teal)" stroke="var(--stroke)" stroke-width="1.2"/><text x="150" y="1225.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Audit Database</text><text x="150" y="1243.6" text-anchor="middle" font-size="12" fill="var(--sub)">Violations &amp; Status</text><rect x="48" y="1287.5" width="204" height="58" rx="14" fill="var(--teal)" stroke="var(--stroke)" stroke-width="1.2"/><text x="150" y="1312.1" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">config/branding.json</text><text x="150" y="1330.6" text-anchor="middle" font-size="12" fill="var(--sub)">&amp; rules.yaml / cameras.yaml</text><rect x="741" y="1059" width="178" height="44" rx="14" fill="var(--accent)" stroke="var(--stroke)" stroke-width="1.2"/><text x="830" y="1085.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">WhatsApp Photo Alert</text><rect x="742.5" y="1125" width="175" height="44" rx="14" fill="var(--accent)" stroke="var(--stroke)" stroke-width="1.2"/><text x="830" y="1151.9" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Telegram Photo Alert</text><rect x="748" y="1191" width="164" height="58" rx="14" fill="var(--accent)" stroke="var(--stroke)" stroke-width="1.2"/><text x="830" y="1215.6" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Barix PA Announcer</text><text x="830" y="1234.1" text-anchor="middle" font-size="12" fill="var(--sub)">(.13 / .16)</text><rect x="726" y="1271" width="208" height="115" rx="14" fill="var(--accent)" stroke="var(--stroke)" stroke-width="1.2"/><text x="830" y="1296.4" text-anchor="middle" font-size="13.5" font-weight="600" fill="var(--ink)">Web Dashboard UI</text><text x="830" y="1314.9" text-anchor="middle" font-size="12" fill="var(--sub)">• Live 6-Camera Matrix</text><text x="830" y="1333.4" text-anchor="middle" font-size="12" fill="var(--sub)">• Audit Logs &amp; Triage</text><text x="830" y="1351.9" text-anchor="middle" font-size="12" fill="var(--sub)">• Gemma 4 Status Pill</text><text x="830" y="1370.4" text-anchor="middle" font-size="12" fill="var(--sub)">• System Settings (Branding)</text><rect x="853.3" y="496.5" width="179" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="942.8" y="510.5" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">/api/gemma-status (10s poll)</text><rect x="1555.3" y="581" width="37" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1573.8" y="595" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Yes</text><rect x="1669.3" y="581" width="31" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1684.8" y="595" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">No</text><rect x="1714.3" y="314.3" width="85" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1756.8" y="328.3" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">False Alarm</text><rect x="1228.5" y="416" width="31" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1244" y="430" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">No</text><rect x="1241.5" y="609.8" width="37" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1260" y="623.8" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Yes</text><rect x="1107" y="881" width="96" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1155" y="895" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Real Violation</text><rect x="1123" y="921" width="96" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1171" y="935" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Real Violation</text><rect x="1910" y="558" width="96" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1958" y="572" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Real Violation</text><rect x="1926" y="604" width="96" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1974" y="618" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Real Violation</text><rect x="1942" y="643" width="96" height="20" rx="10" fill="var(--bg)" stroke="var(--stroke)" stroke-width="0.8"/><text x="1990" y="657" text-anchor="middle" font-size="11.5" font-weight="500" fill="var(--ink)">Real Violation</text></svg>gemini-mermaid.svg…]()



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
