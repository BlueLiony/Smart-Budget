"""
Configuration Module for SmartBudget Application

This module contains all configuration constants, settings, and themes
used throughout the SmartBudget application. Centralizing these values
improves maintainability and makes customization easier.
"""

from typing import Dict, List, Tuple

# ============================================================================
# APPLICATION METADATA
# ============================================================================

APP_NAME: str = "SmartBudget Pro"
APP_VERSION: str = "1.0"
APP_SUBTITLE: str = "🚀 Advanced Personal Finance Dashboard"
APP_ICON: str = "💼"

# ============================================================================
# WINDOW CONFIGURATION
# ============================================================================

# Main window dimensions
WINDOW_WIDTH: int = 1000
WINDOW_HEIGHT: int = 800
MIN_WINDOW_WIDTH: int = 900
MIN_WINDOW_HEIGHT: int = 700

# Initial window size (for centering)
INITIAL_WIDTH: int = 800
INITIAL_HEIGHT: int = 700

# Header dimensions
HEADER_HEIGHT: int = 100

# ============================================================================
# BUDGET SETTINGS
# ============================================================================

# Default budget threshold (80% of income triggers warning)
DEFAULT_BUDGET_THRESHOLD: float = 0.8

# Default savings goal
DEFAULT_SAVINGS_GOAL: float = 0.0

# Default monthly income
DEFAULT_MONTHLY_INCOME: float = 0.0

# ============================================================================
# EXPENSE CATEGORIES
# ============================================================================

DEFAULT_EXPENSE_CATEGORIES: List[str] = [
    "Food",
    "Transport",
    "Bills",
    "Entertainment",
    "Healthcare",
    "Shopping",
    "Miscellaneous"
]

# ============================================================================
# UI THEME - DARK MODE COLOR SCHEME
# ============================================================================

DARK_THEME_COLORS: Dict[str, str] = {
    # Primary colors
    "primary": "#007ACC",
    "primary_dark": "#005a9e",

    # Secondary and neutral colors
    "secondary": "#8A8A8A",

    # Status colors
    "success": "#4CAF50",
    "warning": "#FF9800",
    "danger": "#F44336",

    # Background colors
    "background": "#1E1E1E",
    "surface": "#2D2D2D",
    "surface_light": "#3D3D3D",

    # Text colors
    "text_primary": "#FFFFFF",
    "text_secondary": "#B0B0B0",
    "text_muted": "#808080",

    # UI element colors
    "border": "#404040",
    "accent": "#FF4081",

    # Graph colors
    "graph_bg": "#252525",
    "graph_grid": "#404040"
}

# Category chart colors
CATEGORY_CHART_COLORS: List[str] = [
    "#007ACC",  # Blue
    "#4CAF50",  # Green
    "#FF9800",  # Orange
    "#F44336",  # Red
    "#FF4081",  # Pink
    "#9C27B0",  # Purple
    "#FF5722"   # Deep Orange
]

# ============================================================================
# TYPOGRAPHY
# ============================================================================

# Font families (with fallbacks)
FONT_PRIMARY: str = "Segoe UI"
FONT_FALLBACK_1: str = "Arial"
FONT_FALLBACK_2: str = "Helvetica"
FONT_MONO: str = "Consolas"

# Font sizes
FONT_SIZE_TITLE: int = 24
FONT_SIZE_HEADER: int = 22
FONT_SIZE_SUBHEADER: int = 16
FONT_SIZE_HEADING: int = 14
FONT_SIZE_BODY: int = 11
FONT_SIZE_SMALL: int = 10
FONT_SIZE_TINY: int = 9
FONT_SIZE_ICON: int = 24

# Font weights
FONT_WEIGHT_BOLD: str = "bold"
FONT_WEIGHT_NORMAL: str = "normal"

# ============================================================================
# COMPONENT DIMENSIONS
# ============================================================================

# Button dimensions
BUTTON_WIDTH: int = 120
BUTTON_HEIGHT: int = 35
BUTTON_WIDTH_LARGE: int = 150
BUTTON_HEIGHT_LARGE: int = 45
BUTTON_WIDTH_MEDIUM: int = 140
BUTTON_HEIGHT_MEDIUM: int = 40
BUTTON_BORDER_RADIUS: int = 8

# Card dimensions
CARD_HEIGHT_STAT: int = 120
CARD_PADDING_X: int = 20
CARD_PADDING_Y: int = 15

# Graph dimensions
GRAPH_WIDTH: int = 500
GRAPH_HEIGHT: int = 300
GRAPH_PADDING: int = 40

# Progress bar
PROGRESS_BAR_HEIGHT: int = 20

# Spacing
SPACING_SMALL: int = 5
SPACING_MEDIUM: int = 10
SPACING_LARGE: int = 20
SPACING_XLARGE: int = 30

# ============================================================================
# ANIMATION SETTINGS
# ============================================================================

# Animation frames and timing
ANIMATION_MAX_STEPS: int = 30
ANIMATION_FPS: int = 16  # ~60 FPS
ANIMATION_SUCCESS_DURATION: int = 100  # milliseconds

# ============================================================================
# REPORT SETTINGS
# ============================================================================

# Report directory
REPORT_DIRECTORY: str = "data"

# Report filename format
REPORT_FILENAME_FORMAT: str = "budget_report_{timestamp}.txt"
REPORT_TIMESTAMP_FORMAT: str = "%Y%m%d_%H%M%S"
REPORT_DISPLAY_TIMESTAMP_FORMAT: str = "%Y-%m-%d %H:%M:%S"

# Report dimensions
REPORT_WIDTH: int = 60
REPORT_LINE_WIDTH: int = 30

# ============================================================================
# MESSAGES AND TEXT
# ============================================================================

# Welcome message
WELCOME_MESSAGE: str = """Welcome to SmartBudget - Your Personal Budgeting Assistant!

Features:
• Track monthly income and expenses
• Set and monitor savings goals
• Get budget warnings and alerts
• Generate and export detailed reports

Start by setting your monthly income!"""

# Status indicators
STATUS_ON_TRACK: str = "● On Track"
STATUS_WARNING: str = "● Warning"
STATUS_OVER_BUDGET: str = "● Over Budget"

# Status colors for header
STATUS_COLOR_ON_TRACK: str = "#90EE90"
STATUS_COLOR_WARNING: str = "#FFD700"
STATUS_COLOR_OVER_BUDGET: str = "#FF6B6B"

# Error messages
ERROR_NO_INCOME: str = "Please enter an income amount."
ERROR_NO_EXPENSE: str = "Please enter an expense amount."
ERROR_NO_SAVINGS_GOAL: str = "Please enter a savings goal amount."
ERROR_MISSING_DEPENDENCIES: str = "ERROR: Missing required dependencies."
ERROR_MODULE_INFO: str = (
    "Please ensure all SmartBudget modules are in the same directory."
)

# Success messages
SUCCESS_INCOME_SET: str = "Income set to ${:.2f}"
SUCCESS_EXPENSE_ADDED: str = "Added ${:.2f} expense in {}"
SUCCESS_SAVINGS_GOAL_SET: str = "Savings goal set to ${:.2f}"
SUCCESS_EXPENSES_CLEARED: str = "All expenses have been cleared."
SUCCESS_REPORT_EXPORTED: str = "Report exported to:\n{}"
SUCCESS_REPORT_SAVED: str = "Report saved to:\n{}"

# Confirmation messages
CONFIRM_CLEAR_EXPENSES: str = "Are you sure you want to clear all expenses?"

# Display labels
LABEL_MONTHLY_INCOME: str = "Monthly Income"
LABEL_TOTAL_EXPENSES: str = "Total Expenses"
LABEL_REMAINING_BALANCE: str = "Remaining Balance"
LABEL_SET_INCOME: str = "Set Monthly Income"
LABEL_ADD_EXPENSE: str = "Add Expense"
LABEL_SAVINGS_ALERTS: str = "Savings & Alerts"
LABEL_EXPENSE_BREAKDOWN: str = "Expense Breakdown"
LABEL_BUDGET_ALERTS: str = "Budget Alerts"

# Placeholders
PLACEHOLDER_INCOME: str = "Enter monthly income..."
PLACEHOLDER_AMOUNT: str = "Amount..."
PLACEHOLDER_DESCRIPTION: str = "Description (optional)..."
PLACEHOLDER_SAVINGS_GOAL: str = "Target amount..."

# Empty states
EMPTY_STATE_NO_EXPENSES: str = "📊 No expenses to display\nAdd some expenses to see the chart"
EMPTY_STATE_NO_RECENT: str = "No recent transactions"
EMPTY_STATE_NO_GOAL: str = "No savings goal set"
EMPTY_STATE_NO_WARNINGS: str = "✓ No budget warnings\nYou're doing great!"

# ============================================================================
# VALIDATION CONSTANTS
# ============================================================================

# Minimum percentage for showing category labels in pie chart
MIN_LABEL_PERCENTAGE: float = 5.0

# Minimum significant slice angle for pie chart
MIN_SIGNIFICANT_SLICE_ANGLE: float = 20.0

# Pie chart radius multipliers
PIE_CHART_RADIUS_MULTIPLIER: float = 0.33
PIE_CHART_INNER_RADIUS_MULTIPLIER: float = 0.4
PIE_CHART_LABEL_RADIUS_MULTIPLIER: float = 0.7

# Recent transactions limit
RECENT_TRANSACTIONS_LIMIT: int = 5

# Description truncation
DESCRIPTION_MAX_LENGTH: int = 20

# ============================================================================
# FILE DIALOG SETTINGS
# ============================================================================

FILE_DIALOG_TITLE: str = "Save Budget Report"
FILE_DIALOG_DEFAULT_EXT: str = ".txt"
FILE_DIALOG_TYPES: List[Tuple[str, str]] = [
    ("Text files", "*.txt"),
    ("All files", "*.*")
]

# ============================================================================
# REPORT WINDOW SETTINGS
# ============================================================================

REPORT_WINDOW_WIDTH: int = 800
REPORT_WINDOW_HEIGHT: int = 650
REPORT_WINDOW_TITLE: str = "📊 Budget Report - SmartBudget Pro"
REPORT_WINDOW_HEADER_HEIGHT: int = 60
REPORT_TEXT_PADDING: int = 15


def get_font_tuple(
    family: str = FONT_PRIMARY,
    size: int = FONT_SIZE_BODY,
    weight: str = FONT_WEIGHT_NORMAL
) -> Tuple:
    """
    Get a font tuple with fallback support.

    Args:
        family: Font family name
        size: Font size
        weight: Font weight ('normal' or 'bold')

    Returns:
        Tuple representing the font configuration
    """
    return (family, size, weight)
