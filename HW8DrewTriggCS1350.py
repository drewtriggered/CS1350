
import os


def practice_3_complete_pattern():
    """Practice with try-except-else-finally"""
    print("\n" + "=" * 50)
    print("EXERCISE 3: Complete Exception Pattern")
    print("=" * 50)

    def process_file(filename):
        """Read file, process content, ensure file is closed. Return processed content or None."""
        file = None
        try:
            file = open(filename, "r")
        except FileNotFoundError:
            print(f"  Error: '{filename}' was not found.")
            return None
        except PermissionError:
            print(f"  Error: no permission to open '{filename}'.")
            return None
        else:
            content = file.read()
            processed = " | ".join(line.strip().upper() for line in content.splitlines() if line.strip())
            return processed
        finally:
            if file is not None and not file.closed:
                file.close()
                print(f"  File '{filename}' closed.")

    test_files = ["exists.txt", "missing.txt", "/root/file"]
    for filename in test_files:
        result = process_file(filename)
        print(f"Processing '{filename}': {result}")

    class ResourceManager:
        def __init__(self, name):
            self.name = name
            self.resource = None

        def acquire(self, should_fail=False):
            """Acquire resource - might fail."""
            print(f"  Acquiring {self.name}...")
            if should_fail:
                raise RuntimeError(f"Could not acquire {self.name}: connection refused")
            self.resource = f"{self.name} connection"
            print(f"  {self.name} acquired.")

        def release(self):
            """Release resource - must always happen."""
            if self.resource is not None:
                print(f"  Releasing {self.resource}.")
                self.resource = None
            else:
                print(f"  Nothing to release for {self.name}.")

        def use(self):
            """Use resource - only if acquired."""
            if self.resource is None:
                raise RuntimeError(f"Cannot use {self.name}: not acquired")
            print(f"  Using {self.resource} to run a query.")
            return "query results"

    rm = ResourceManager("Database")

    for should_fail in (False, True):
        label = "failure" if should_fail else "success"
        print(f"\nResource test ({label} case):")
        try:
            rm.acquire(should_fail=should_fail)
        except RuntimeError as e:
            print(f"  Error: {e}")
        else:
            result = rm.use()
            print(f"  Result: {result}")
        finally:
            rm.release()


def practice_2_custom_exceptions():
    """Practice creating and using custom exceptions"""
    print("\n" + "=" * 50)
    print("EXERCISE 5: Custom Exceptions")
    print("=" * 50)

    class GameError(Exception):
        """Base class for game exceptions."""
        pass

    class InvalidMoveError(GameError):
        """Invalid game move."""

        def __init__(self, position, reason):
            self.position = position
            self.reason = reason
            super().__init__(f"Position {position} - {reason}")

    class GameOverError(GameError):
        """Game has ended."""

        def __init__(self, winner):
            self.winner = winner
            super().__init__(f"The game is over. Winner: {winner}")

    class TicTacToe:
        def __init__(self):
            self.board = [[' ' for _ in range(3)] for _ in range(3)]
            self.current_player = 'X'
            self.game_over = False
            self.winner = None

        def make_move(self, row, col):
            if self.game_over:
                raise GameOverError(self.winner)

            if not (0 <= row < 3 and 0 <= col < 3):
                raise InvalidMoveError((row, col), "out of bounds (must be 0-2)")

            if self.board[row][col] != ' ':
                raise InvalidMoveError(
                    (row, col), f"already taken by {self.board[row][col]}"
                )

            self.board[row][col] = self.current_player
            if self._check_winner(self.current_player):
                self.game_over = True
                self.winner = self.current_player
            elif all(cell != ' ' for r in self.board for cell in r):
                self.game_over = True
                self.winner = "Draw"
            else:
                self.current_player = 'O' if self.current_player == 'X' else 'X'

        def _check_winner(self, p):
            b = self.board
            lines = (
                b[0], b[1], b[2],
                [b[0][0], b[1][0], b[2][0]],
                [b[0][1], b[1][1], b[2][1]],
                [b[0][2], b[1][2], b[2][2]],
                [b[0][0], b[1][1], b[2][2]],
                [b[0][2], b[1][1], b[2][0]],
            )
            return any(all(cell == p for cell in line) for line in lines)

    game = TicTacToe()
    test_moves = [(0, 0), (0, 0), (5, 5)]
    for row, col in test_moves:
        try:
            game.make_move(row, col)
            print(f"✅ Move ({row}, {col}) successful")
        except InvalidMoveError as e:
            print(f"❌ Invalid move: {e}")
        except GameOverError as e:
            print(f"🏁 Game over: {e}")

    print("\nExtra test: game over")
    game2 = TicTacToe()
    for row, col in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (2, 2)]:
        try:
            game2.make_move(row, col)
            print(f"✅ Move ({row}, {col}) successful")
        except InvalidMoveError as e:
            print(f"❌ Invalid move: {e}")
        except GameOverError as e:
            print(f"🏁 Game over: {e}")


def practice_3_complete_system():
    """Build a complete error handling system"""
    print("\n" + "=" * 50)
    print("EXERCISE 6: Complete Error Handler")
    print("=" * 50)

    class FileProcessor:
        def __init__(self):
            self.processed_files = []
            self.failed_files = []

        def process_file(self, filename):
            """Process a single file with complete error handling."""
            file = None
            try:
                file = open(filename, "r")
                content = file.read()
            except FileNotFoundError:
                self.failed_files.append((filename, "File not found"))
                print(f"  ❌ {filename}: file not found")
                return None
            except PermissionError:
                self.failed_files.append((filename, "Permission denied"))
                print(f"  ❌ {filename}: permission denied")
                return None
            except Exception as e:
                self.failed_files.append((filename, f"{type(e).__name__}: {e}"))
                print(f"  ❌ {filename}: {type(e).__name__}")
                return None
            else:
                lines = content.splitlines()
                words = content.split()
                summary = {"lines": len(lines), "words": len(words)}
                self.processed_files.append((filename, summary))
                print(f"  ✅ {filename}: {summary['lines']} lines, {summary['words']} words")
                return summary
            finally:
                if file is not None and not file.closed:
                    file.close()

        def process_directory(self, directory):
            """Process all files in directory, collecting errors."""
            try:
                entries = sorted(os.listdir(directory))
            except (FileNotFoundError, PermissionError, NotADirectoryError) as e:
                self.failed_files.append((directory, f"{type(e).__name__}: {e}"))
                print(f"  ❌ Could not read directory '{directory}': {type(e).__name__}")
                return

            for name in entries:
                path = os.path.join(directory, name)
                if os.path.isfile(path):
                    self.process_file(path)

        def get_report(self):
            """Get processing report."""
            total = len(self.processed_files) + len(self.failed_files)
            return {
                "total": total,
                "succeeded": len(self.processed_files),
                "failed": len(self.failed_files),
                "processed_files": [name for name, _ in self.processed_files],
                "failed_files": [f"{name} ({reason})" for name, reason in self.failed_files],
            }

    processor = FileProcessor()
    for filename in ["valid.txt", "missing.txt", "/root/restricted.txt"]:
        processor.process_file(filename)
    report = processor.get_report()
    print(f"Report: {report}")

    print("\nExtra test: process_directory('.')")
    dir_processor = FileProcessor()
    dir_processor.process_directory(".")
    print(f"Directory report: {dir_processor.get_report()}")


if __name__ == "__main__":
    practice_3_complete_pattern()
    practice_2_custom_exceptions()
    practice_3_complete_system()