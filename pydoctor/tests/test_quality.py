from pydoctor.quality import CodeQuality


def test_python_file_count():

    quality = CodeQuality(".")

    count = quality.count_files()

    assert count > 0