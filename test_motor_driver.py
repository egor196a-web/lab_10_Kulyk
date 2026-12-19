"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 2
Виконав: Кулик Єгор Павлович
Група: СУ-51
Форма навчання: денна
"""

import pytest
from motor_driver import MotorDriver


# =====================================================================
# Завдання 2.1. Базові тести


def test_basic_functionality():
    m_d = MotorDriver(3000)
    assert m_d.calculate_power(220, 5) == 1100


# =====================================================================
# Завдання 2.2. Перевірка винятків


def test_invalid_type_raises_error():
    m_d = MotorDriver(3000)
    with pytest.raises(TypeError):
        m_d.calculate_pwm("сто")


def test_invalid_value_raises_error():
    m_d = MotorDriver(3000)
    with pytest.raises(ValueError):
        m_d.calculate_pwm(-50)


# =====================================================================
# Завдання 2.3. Параметризація


@pytest.mark.parametrize(
    "current_amps, expected",
    [
        (10.0, "NORMAL"),
        (15.0, "WARNING"),
        (16.0, "CRITICAL_OVERLOAD")
    ]
)
def test_with_parametrize(current_amps, expected):
    m_d = MotorDriver(3000)
    assert m_d.check_overload(current_amps) == expected


# =====================================================================
# Завдання 2.4. Використання фікстур


@pytest.fixture
def driver_2000():
    """Фікстура"""
    return MotorDriver(2000)


def test_scenario_1_with_fixture(driver_2000):
    assert driver_2000.calculate_pwm(1000) == 127


def test_scenario_2_with_fixture(driver_2000):
    assert driver_2000.calculate_pwm(0) == 0
