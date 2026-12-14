"""Per-run Allure results and Playwright evidence."""

import shutil
import subprocess
from datetime import datetime
from pathlib import Path

import allure
import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    if not config.option.collectonly and not config.option.allure_report_dir:
        run = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        config.option.allure_report_dir = str(config.rootpath / "reports" / run / "results")


def pytest_runtest_setup(item):
    feature = item.path.stem.removeprefix("test_").replace("_", " ").title()
    allure.dynamic.feature(feature)
    if item.get_closest_marker("smoke"):
        allure.dynamic.severity(allure.severity_level.CRITICAL)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # Playwright finalizes screenshots and traces during teardown.
    yield
    if call.when != "teardown":
        return
    folder = item.funcargs.get("output_path")
    if not folder:
        return
    for file in sorted(Path(folder).glob("*")):
        if file.suffix == ".png":
            allure.attach.file(str(file), name=file.stem, attachment_type=allure.attachment_type.PNG)
        elif file.suffix == ".zip" and file.name.startswith("trace"):
            allure.attach.file(
                str(file), name="Playwright Trace", attachment_type="application/zip", extension="zip"
            )


def pytest_terminal_summary(terminalreporter, config):
    if config.option.collectonly or not config.option.allure_report_dir:
        return
    results = Path(config.option.allure_report_dir).resolve()
    if not any(results.glob("*-result.json")):
        return
    terminalreporter.write_line(f"Allure results: {results}")
    # Explicit --alluredir is for raw results, including CI runs.
    if results.parent.parent != config.rootpath / "reports" or results.name != "results":
        return
    cli_dir = config.rootpath / ".venv/allure-cli/node_modules/allure-commandline/dist/bin"
    cli = shutil.which("allure", path=str(cli_dir)) or shutil.which("allure")
    if not cli:
        terminalreporter.write_line("Allure CLI missing. See docs/test-suites.md.", yellow=True)
        return
    destination = results.parent / "html"
    command = [cli, "generate", str(results), "--single-file", "-o", str(destination)]
    completed = subprocess.run(command, check=False)
    if completed.returncode:
        terminalreporter.write_line(f"Allure generation failed ({completed.returncode})", red=True)
    else:
        terminalreporter.write_line(f"Allure report: {destination / 'index.html'}")
