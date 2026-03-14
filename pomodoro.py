#!/usr/bin/env python3
"""
Pomodoro Timer - A beautiful CLI-based productivity timer
"""

import time
import sys
import os
from datetime import datetime
import argparse
import json
from pathlib import Path

# ANSI color codes and control sequences
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

    # Cursor control
    HIDE_CURSOR = '\033[?25l'
    SHOW_CURSOR = '\033[?25h'
    CLEAR_LINE = '\033[2K'
    MOVE_UP = '\033[{}A'
    MOVE_TO_START = '\r'

class PomodoroTimer:
    def __init__(self, work_time=25, short_break=5, long_break=15, sessions_until_long=4):
        self.work_time = work_time * 60  # Convert to seconds
        self.short_break = short_break * 60
        self.long_break = long_break * 60
        self.sessions_until_long = sessions_until_long
        self.session_count = 0
        self.total_pomodoros = 0
        self.paused = False

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')

    def draw_progress_bar(self, current, total, width=50):
        """Draw a beautiful progress bar"""
        progress = current / total
        filled = int(width * progress)
        bar = '█' * filled + '░' * (width - filled)
        percentage = int(progress * 100)
        return f"{bar} {percentage}%"

    def format_time(self, seconds):
        """Format seconds to MM:SS"""
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins:02d}:{secs:02d}"

    def draw_initial_display(self, session_type, session_num):
        """Draw the static part of the display once"""
        self.clear_screen()

        # Session info
        if session_type == "WORK":
            color = Colors.RED
            emoji = "💼"
        elif session_type == "SHORT BREAK":
            color = Colors.GREEN
            emoji = "☕"
        else:
            color = Colors.BLUE
            emoji = "🌴"

        # Header
        print(f"\n{Colors.BOLD}{Colors.CYAN}╔{'═' * 60}╗{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}║{' ' * 18}🍅 POMODORO TIMER 🍅{' ' * 22}║{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}╚{'═' * 60}╝{Colors.RESET}\n")
        print(f"{Colors.BOLD}{color}{emoji} Session #{session_num}: {session_type} {emoji}{Colors.RESET}")
        print(f"\n{Colors.YELLOW}Total Pomodoros Completed: {self.total_pomodoros}{Colors.RESET}\n")
        print(f"{Colors.CYAN}{'─' * 60}{Colors.RESET}")
        print(f"{Colors.WHITE}Press Ctrl+C to pause/quit{Colors.RESET}")
        print(f"{Colors.CYAN}{'─' * 60}{Colors.RESET}\n")

        print(Colors.HIDE_CURSOR, end='', flush=True)
        return color

    def update_timer_display(self, remaining, total, color):
        """Update only the timer and progress bar in one line"""
        time_str = self.format_time(remaining)
        progress_bar = self.draw_progress_bar(total - remaining, total, 40)

        # Use \r to return to start of line and overwrite
        print(f"\r{Colors.BOLD}{Colors.WHITE}{time_str}{Colors.RESET} │ {color}{progress_bar}{Colors.RESET}", end='', flush=True)

    def play_notification(self):
        """Play a simple beep notification"""
        try:
            # Try to play a system beep
            print('\a', end='', flush=True)
        except:
            pass

    def run_timer(self, duration, session_type, session_num):
        """Run a timer for the given duration"""
        try:
            # Draw static parts once
            color = self.draw_initial_display(session_type, session_num)

            # Update dynamic parts
            for remaining in range(duration, 0, -1):
                self.update_timer_display(remaining, duration, color)
                time.sleep(1)

            # Timer completed - show cursor again
            print(Colors.SHOW_CURSOR, end='', flush=True)
            self.clear_screen()
            print(f"\n{Colors.BOLD}{Colors.GREEN}╔{'═' * 60}╗{Colors.RESET}")
            print(f"{Colors.BOLD}{Colors.GREEN}║{' ' * 20}✓ SESSION COMPLETE! ✓{' ' * 20}║{Colors.RESET}")
            print(f"{Colors.BOLD}{Colors.GREEN}╚{'═' * 60}╝{Colors.RESET}\n")

            self.play_notification()
            time.sleep(2)

        except KeyboardInterrupt:
            print(Colors.SHOW_CURSOR, end='', flush=True)
            self.handle_interrupt()

    def handle_interrupt(self):
        """Handle keyboard interrupt"""
        print(f"\n\n{Colors.YELLOW}⏸ Timer paused!{Colors.RESET}")
        print(f"\n{Colors.WHITE}Options:{Colors.RESET}")
        print(f"  {Colors.GREEN}[C]ontinue{Colors.RESET}")
        print(f"  {Colors.RED}[Q]uit{Colors.RESET}")

        choice = input(f"\n{Colors.CYAN}Your choice: {Colors.RESET}").lower()

        if choice == 'q':
            self.save_session()
            print(f"\n{Colors.YELLOW}Session saved! Keep up the good work! 👍{Colors.RESET}\n")
            sys.exit(0)
        elif choice == 'c':
            pass
        else:
            print(f"{Colors.RED}Invalid choice. Quitting...{Colors.RESET}")
            sys.exit(1)

    def save_session(self):
        """Save session statistics"""
        config_dir = Path.home() / '.pomodoro'
        config_dir.mkdir(exist_ok=True)
        stats_file = config_dir / 'stats.json'

        stats = {'total_pomodoros': self.total_pomodoros, 'last_session': str(datetime.now())}

        try:
            with open(stats_file, 'w') as f:
                json.dump(stats, f, indent=2)
        except:
            pass

    def start(self):
        """Start the Pomodoro timer cycle"""
        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.CYAN}🍅 Starting Pomodoro Timer! 🍅{Colors.RESET}\n")
        print(f"{Colors.WHITE}Work: {self.work_time // 60} min | Short Break: {self.short_break // 60} min | Long Break: {self.long_break // 60} min{Colors.RESET}\n")
        time.sleep(2)

        try:
            while True:
                self.session_count += 1

                # Work session
                self.run_timer(self.work_time, "WORK", self.session_count)
                self.total_pomodoros += 1

                # Determine break type
                if self.session_count % self.sessions_until_long == 0:
                    break_duration = self.long_break
                    break_type = "LONG BREAK"
                else:
                    break_duration = self.short_break
                    break_type = "SHORT BREAK"

                # Break session
                self.run_timer(break_duration, break_type, self.session_count)

        except KeyboardInterrupt:
            print(Colors.SHOW_CURSOR, end='', flush=True)
            self.save_session()
            print(f"\n{Colors.YELLOW}Timer stopped! Total Pomodoros: {self.total_pomodoros}{Colors.RESET}\n")
            sys.exit(0)


def main():
    parser = argparse.ArgumentParser(
        description='🍅 Pomodoro Timer - Boost your productivity!',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('-w', '--work', type=int, default=25,
                        help='Work session duration in minutes (default: 25)')
    parser.add_argument('-s', '--short-break', type=int, default=5,
                        help='Short break duration in minutes (default: 5)')
    parser.add_argument('-l', '--long-break', type=int, default=15,
                        help='Long break duration in minutes (default: 15)')
    parser.add_argument('-c', '--cycles', type=int, default=4,
                        help='Number of cycles until long break (default: 4)')

    args = parser.parse_args()

    timer = PomodoroTimer(
        work_time=args.work,
        short_break=args.short_break,
        long_break=args.long_break,
        sessions_until_long=args.cycles
    )

    timer.start()


if __name__ == "__main__":
    main()
