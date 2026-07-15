from pydoctor.security import SecurityScanner


def test_gitignore_detection():

    scanner = SecurityScanner(".")

    assert scanner.check_gitignore() is True