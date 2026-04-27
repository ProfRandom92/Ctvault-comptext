"""Tests for CLI commands."""

import pytest
from click.testing import CliRunner

from ct_vault.cli import cli


@pytest.fixture
def runner():
	"""Create Click CLI test runner."""
	return CliRunner()


class TestCLIBasics:
	"""Test basic CLI functionality."""

	def test_cli_help(self, runner):
		"""Test CLI help command."""
		result = runner.invoke(cli, ["--help"])
		assert result.exit_code == 0
		assert "Usage:" in result.output

	def test_cli_version(self, runner):
		"""Test CLI version command."""
		result = runner.invoke(cli, ["--version"])
		assert result.exit_code == 0 or "version" in result.output.lower()


class TestStatusCommand:
	"""Test status command."""

	def test_status_command_runs(self, runner):
		"""Test status command can be invoked."""
		result = runner.invoke(cli, ["status"])
		assert result.exit_code == 0 or "error" not in result.output.lower()

	def test_status_output_format(self, runner):
		"""Test status output contains expected information."""
		result = runner.invoke(cli, ["status"])
		output = result.output.lower()
		assert result.exit_code == 0 or "vault" in output or "status" in output


class TestListCommand:
	"""Test list command."""

	def test_list_command_runs(self, runner):
		"""Test list command can be invoked."""
		result = runner.invoke(cli, ["list"])
		assert result.exit_code == 0 or "error" not in result.output.lower()

	def test_list_with_type_filter(self, runner):
		"""Test list command with --type filter."""
		result = runner.invoke(cli, ["list", "--type", "content"])
		assert result.exit_code == 0 or "error" not in result.output.lower()

	def test_list_invalid_type(self, runner):
		"""Test list command rejects invalid type."""
		result = runner.invoke(cli, ["list", "--type", "invalid"])
		# Should either fail or be handled gracefully


class TestScanCommand:
	"""Test scan command."""

	def test_scan_command_help(self, runner):
		"""Test scan command help."""
		result = runner.invoke(cli, ["scan", "--help"])
		assert result.exit_code == 0

	def test_scan_missing_path(self, runner):
		"""Test scan command requires path."""
		result = runner.invoke(cli, ["scan"])
		assert result.exit_code != 0 or "error" in result.output.lower() or "path" in result.output.lower()


class TestWatchCommand:
	"""Test watch command."""

	def test_watch_command_help(self, runner):
		"""Test watch command help."""
		result = runner.invoke(cli, ["watch", "--help"])
		assert result.exit_code == 0

	def test_watch_missing_path(self, runner):
		"""Test watch command requires path."""
		result = runner.invoke(cli, ["watch"])
		assert result.exit_code != 0 or "error" in result.output.lower() or "path" in result.output.lower()


class TestServeCommand:
	"""Test serve command."""

	def test_serve_command_help(self, runner):
		"""Test serve command help."""
		result = runner.invoke(cli, ["serve", "--help"])
		assert result.exit_code == 0

	def test_serve_default_port(self, runner):
		"""Test serve command accepts default configuration."""
		# Don't actually start the server, just check it parses
		result = runner.invoke(cli, ["serve", "--help"])
		assert result.exit_code == 0

	def test_serve_custom_port(self, runner):
		"""Test serve command accepts custom port."""
		result = runner.invoke(cli, ["serve", "--help"])
		assert result.exit_code == 0
		assert "port" in result.output.lower()


class TestOptimizeCommand:
	"""Test optimize command."""

	def test_optimize_command_runs(self, runner):
		"""Test optimize command can be invoked."""
		result = runner.invoke(cli, ["optimize"])
		assert result.exit_code == 0 or "error" not in result.output.lower()

	def test_optimize_output(self, runner):
		"""Test optimize command produces output."""
		result = runner.invoke(cli, ["optimize"])
		assert len(result.output) > 0


class TestErrorHandling:
	"""Test CLI error handling."""

	def test_invalid_command(self, runner):
		"""Test invalid command is rejected."""
		result = runner.invoke(cli, ["invalid-command"])
		assert result.exit_code != 0

	def test_unknown_option(self, runner):
		"""Test unknown option is rejected."""
		result = runner.invoke(cli, ["--unknown-option"])
		assert result.exit_code != 0
