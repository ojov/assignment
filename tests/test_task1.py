import builtins
import pytest


def test_child_discount(monkeypatch, capsys):
  # Simulate inputs: age < 18, membership any
  inputs = iter(['10', 'regular'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task1
  captured = capsys.readouterr()
  assert "Child discount" in captured.out


def test_premium_adult_discount(monkeypatch, capsys):
  # Simulate inputs: age >= 18, premium membership
  inputs = iter(['25', 'premium'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task1
  captured = capsys.readouterr()
  assert "Premium adult discount" in captured.out


def test_regular_adult_no_discount(monkeypatch, capsys):
  # Simulate inputs: age >= 18, regular membership
  inputs = iter(['30', 'regular'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task1
  captured = capsys.readouterr()
  assert "No discount" in captured.out


def test_invalid_membership(monkeypatch, capsys):
  # Simulate inputs: age >= 18, invalid membership
  inputs = iter(['40', 'gold'])
  monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
  
  import tasks.task1
  captured = capsys.readouterr()
  assert "Invalid membership type" in captured.out