from pathlib import Path


class LoggedErrGenerator:
    """Reads a .log file, keeps only ERROR lines, trims each one to the text
    up to 'ERROR' plus the next 5 words, and writes them to <name>_2.log."""

    WORDS_AFTER_ERROR = 5

    def __init__(self, log_file_path: str) -> None:
        self.__path = Path(log_file_path)
        if self.__path.suffix != ".log":
            raise ValueError("File must be a .log file")
        self.__new_file_path = self.__path.with_name(f"{self.__path.stem}_2.log")
        self.__file_object = None
        self.__new_file_object = None

    def __enter__(self):
        self.__file_object = open(self.__path, "r", encoding="utf-8")
        try:
            self.__new_file_object = open(self.__new_file_path, "w", encoding="utf-8")
        except Exception:
            self.__file_object.close()
            raise
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        if self.__file_object:
            self.__file_object.close()
        if self.__new_file_object:
            self.__new_file_object.close()
        return False

    def __iter__(self):
        if self.__file_object is None:
            raise RuntimeError("Use inside a 'with' block")
        for line in self.__file_object:  # lazy: one line at a time
            words = line.split()
            if "ERROR" in words:
                end = words.index("ERROR") + 1 + self.WORDS_AFTER_ERROR
                error_line = " ".join(words[:end])
                self.__new_file_object.write(error_line + "\n")
                yield error_line


if __name__ == "__main__":
    with LoggedErrGenerator("app.log") as errors:
        for err in errors:
            print(err)
