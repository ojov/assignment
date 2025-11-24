import builtins
import pytest


def test_grade_a(monkeypatch, capsys):
  # Score + bonus >= 90
  inputs = iter(['85', '10'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import assignments.assignment2
  captured = capsys.readouterr()
  assert "A" in captured.out


def test_grade_b(monkeypatch, capsys):
  # Score + bonus >= 75 and < 90
  inputs = iter(['70', '5'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import assignments.assignment2
  captured = capsys.readouterr()
  assert "B" in captured.out


def test_grade_c(monkeypatch, capsys):
  # Score + bonus >= 60 and < 75
  inputs = iter(['55', '10'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task2
  captured = capsys.readouterr()
  assert "C" in captured.out


def test_grade_f(monkeypatch, capsys):
  # Score + bonus < 60
  inputs = iter(['50', '5'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task2
  captured = capsys.readouterr()
  assert "F" in captured.out


def test_invalid_bonus(monkeypatch, capsys):
  # Bonus > 10 → invalid
  inputs = iter(['80', '15'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task2
  captured = capsys.readouterr()
  assert "Invalid bonus" in captured.out