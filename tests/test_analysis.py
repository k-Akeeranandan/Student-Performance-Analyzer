
def calculate_readiness(academic, attendance, skills):
    return (
        academic * 0.40 +
        attendance * 0.20 +
        skills * 0.40
    )


def test_readiness_calculation():
    score = calculate_readiness(90, 80, 85)
    assert round(score, 2) == 86.00


def test_low_readiness():
    score = calculate_readiness(50, 60, 55)
    assert round(score, 2) == 54.00


def test_perfect_readiness():
    score = calculate_readiness(100, 100, 100)
    assert score == 100
