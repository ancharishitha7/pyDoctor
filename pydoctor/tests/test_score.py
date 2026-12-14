from pydoctor.score import HealthScore


def test_health_score():

    score = HealthScore()

    score.add_check(
        "Test Check",
        True,
        10
    )

    assert score.get_score() == 100