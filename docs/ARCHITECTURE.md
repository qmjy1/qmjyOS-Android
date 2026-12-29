# Architecture

qmjyOS-Android is an independent Android adaptation repository, not a replacement Android distribution. Upstream AOSP source stays in an external workspace.

Layers:
1. Workspace/build: pinned manifest, environment checks and reproducibility metadata.
2. Kernel: ACK/GKI config fragments and documented patch series.
3. Platform: HAL/AIDL, Binder services, init configuration and SELinux policy.
4. Device: vendor/codename-specific product and hardware adaptation.
5. Compatibility: CTS/VTS plans, profiles and evidence-backed results.

Rules: keep device code under device/<vendor>/<codename>; never commit proprietary blobs, credentials or generated output; document upstream bases for patches; keep host checks runnable without AOSP; never mark unexecuted device tests as passed.
