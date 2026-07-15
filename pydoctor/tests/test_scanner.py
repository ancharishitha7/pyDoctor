from pydoctor.scanner import ProjectScanner


def test_python_project_detection():

    scanner = ProjectScanner(".")

    assert scanner.is_python_project() is True
    