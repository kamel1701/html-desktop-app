import os
import sys
import webview


def resource_path(relative_path: str) -> str:
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, relative_path)


def main() -> None:
    entry_html = resource_path("index.html")
    if not os.path.exists(entry_html):
        raise FileNotFoundError(f"ملف index.html غير موجود في المسار: {entry_html}")

    url = f"file:///{entry_html.replace(os.sep, '/')}"
    webview.create_window(
        title="تطبيقي المكتبي",
        url=url,
        width=1280,
        height=820,
        min_size=(800, 600),
    )
    webview.start()


if __name__ == "__main__":
    main()
