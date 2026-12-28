from bs4 import BeautifulSoup as bs
import html as html_lib

def html_to_text(html) -> str:
    html_bsed = bs(html, "html.parser")
    text = html_bsed.get_text(separator=" ")
    text = html_lib.unescape(text)
    return " ".join(text.split())

def main() -> None:
    assert html_to_text("<p>Python</p><p>SQL</p>") == "Python SQL"
    assert html_to_text("<li>R</li><li>Git</li>") == "R Git"
    assert html_to_text("Docker &amp; Kubernetes") == "Docker & Kubernetes"
    test = "C++&nbsp;and C#"
    expected = "C++ and C#"

    assert html_to_text(test) == expected, f"Expected {repr(expected)}, but we got {repr(html_to_text(test))}"
    print("html_to_text tested has passed 4 in 4")

if __name__ == "__main__":
    main()