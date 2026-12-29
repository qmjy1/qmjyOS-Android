# qmjyOS-Android

Independent Android platform adaptation and compatibility research for qmjyOS. This repository integrates with upstream Android projects; it does not vendor AOSP.

## Scope
- AOSP workspace and reproducible build environment
- Android Common Kernel (ACK) / GKI configuration and patch tracking
- HAL and stable AIDL integration
- Binder system-service integration
- init and SELinux policy
- CTS / VTS planning and result tracking
- Device-family adaptation

## Layout
- build/: build environment and workspace metadata
- kernel/: ACK/GKI config fragments and patch series
- android/: HAL, AIDL, services, init and SELinux
- device/: device-family adaptation templates
- compatibility/: CTS/VTS plans and results
- tools/ and tests/host/: host-side checks
- docs/: architecture and status

## Quick start
Requirements: Python 3 and GNU Make. Run make qm-android-help and make qm-android-check. These checks do not download AOSP or build Android.

AOSP source, vendor blobs, signing keys and generated build output are intentionally not included. See docs/ARCHITECTURE.md and docs/STATUS.md.
