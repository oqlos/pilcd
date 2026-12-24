"""Tests for INV-02 pilcd host/driver scope boundary."""

import pytest

from pilcd_boundary import describe_display_boundary


def test_dsi_and_hdmi_boundaries_are_decoupled_from_offers():
    dsi = describe_display_boundary(source="fixture:pilcd-8a5664c", interface="dsi", hardware_attached=False)
    assert dsi["owner"] == "github:oqlos/pilcd"
    assert dsi["driver_scope"] == "kernel_drm_dsi"
    assert dsi["offer_coupled"] is False
    assert dsi["hardware_status"] == "NOT_RUN_NO_HARDWARE"
    assert dsi["deployment_verified"] is False

    hdmi = describe_display_boundary(source="fixture:pilcd-8a5664c", interface="hdmi", hardware_attached=False)
    assert hdmi["driver_scope"] == "kernel_drm_hdmi"
    assert hdmi["offer_coupled"] is False

    with pytest.raises(ValueError, match="unsupported display interface"):
        describe_display_boundary(source="fixture:pilcd-8a5664c", interface="vga")
