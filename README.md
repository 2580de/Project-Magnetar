# Wi-Fi Spatial Survey & Visualization

Consent-based, owner-operated Wi-Fi environment survey prototype. It inventories nearby access points and authorized test devices, estimates coarse spatial relationships from permitted measurements, and visualizes uncertainty.

## Safety and scope
- Use only on networks/devices you own or have explicit permission to assess.
- No covert tracking of people/devices, stealth mode, persistence, anti-tamper evasion, or bypassing owner controls.
- Wi-Fi RSSI is noisy and cannot provide reliable precise 3D positioning; estimates must show uncertainty.
- Scanning is user-initiated, visible, and stoppable.

## Planned modules
- `src/scanner`: permission-gated measurement interface
- `src/spatial_solver`: coarse estimation and uncertainty
- `src/ai_engine`: transparent scan scheduling / quality scoring
- `src/storage`: local storage and retention controls
- `src/networking`: opt-in encrypted export
- `src/visualization`: 3D scene and confidence display

Python 3.11+ is planned. Implementation will be incremental.
