import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


def _port_is_open(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.25):
            return True
    except OSError:
        return False


def _wait_for_server(port, process, name):
    deadline = time.monotonic() + 30

    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                f"{name} exited with status {process.returncode}."
            )

        if _port_is_open(port):
            return

        time.sleep(0.25)

    raise RuntimeError(f"{name} did not start on port {port} within 30 seconds.")


@pytest.fixture(scope="session")
def local_servers():
    started_processes = []
    servers = [
        (
            "Booking API",
            8000,
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                "8000",
            ],
        ),
        (
            "Voice playground",
            7860,
            [sys.executable, str(REPOSITORY_ROOT / "ui" / "voice_playground.py")],
        ),
    ]

    try:
        for name, port, command in servers:
            if _port_is_open(port):
                continue

            process = subprocess.Popen(
                command,
                cwd=str(REPOSITORY_ROOT),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.STDOUT,
            )
            started_processes.append(process)
            _wait_for_server(port, process, name)

        yield
    finally:
        for process in reversed(started_processes):
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


@pytest.fixture
def page(local_servers):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://127.0.0.1:7860", wait_until="domcontentloaded")
        page.wait_for_timeout(2000)

        yield page

        browser.close()