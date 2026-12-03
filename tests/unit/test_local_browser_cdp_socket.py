from cuawright.webwright.environments import local_browser


def test_direct_cdp_socket_skips_http_page_discovery(monkeypatch):
    def unexpected_probe(*args, **kwargs):
        raise AssertionError("direct WebSocket endpoints must not use HTTP discovery")

    monkeypatch.setattr(local_browser, "_local_cdp_page_targets", unexpected_probe)

    local_browser._ensure_local_cdp_page_target("wss://provider.example/browser?token=test")


def test_direct_cdp_socket_does_not_auto_launch_local_browser(monkeypatch):
    def unexpected_probe(*args, **kwargs):
        raise AssertionError("direct WebSocket endpoints must not probe a local HTTP port")

    monkeypatch.setattr(local_browser, "_is_local_cdp_available", unexpected_probe)

    environment = local_browser.LocalBrowserEnvironment(
        browser_mode="local_cdp",
        local_cdp_url="wss://provider.example/browser?token=test",
        local_cdp_auto_start=True,
    )

    environment._ensure_local_cdp_browser()
