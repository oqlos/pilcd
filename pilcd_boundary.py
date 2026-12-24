"""Host/driver scope boundary and neutral read/display fixture for pilcd (INV-02).

Documents Waveshare 8" DSI vs HDMI driver/host boundary without coupling to any
offer or quoting domain. Hardware display tests remain explicitly NOT_RUN.
"""

from __future__ import annotations

from typing import Any

PILCD_SCHEMA = "oqlos.pilcd.boundary/v1"
SUPPORTED_INTERFACES: frozenset[str] = frozenset({"dsi", "hdmi"})


def describe_display_boundary(
    *,
    source: str,
    interface: str,
    panel_model: str = "Waveshare 8\" DSI",
    host_os: str = "Raspberry Pi OS / Debian",
    hardware_attached: bool = False,
) -> dict[str, Any]:
    """Return a neutral read/display boundary contract decoupled from quoting/offers."""
    if interface not in SUPPORTED_INTERFACES:
        raise ValueError(f"unsupported display interface: {interface!r}")
    return {
        "schema": PILCD_SCHEMA,
        "owner": "github:oqlos/pilcd",
        "source": source,
        "interface": interface,
        "panel_model": panel_model,
        "host_os": host_os,
        "driver_scope": "kernel_drm_dsi" if interface == "dsi" else "kernel_drm_hdmi",
        "offer_coupled": False,
        "hardware_status": "READY_FOR_TEST" if hardware_attached else "NOT_RUN_NO_HARDWARE",
        "deployment_verified": False,
    }
